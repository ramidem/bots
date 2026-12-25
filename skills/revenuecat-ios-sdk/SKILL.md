---
name: revenuecat-ios-sdk
description: Integrate or update the RevenueCat iOS SDK (purchases-ios-spm) in a Swift/SwiftUI app. Use when wiring subscriptions, entitlements, offerings, PaywallView, or CustomerCenterView while keeping a BillingService protocol seam for offline tests and previews.
---

# RevenueCat iOS SDK Integration

Integrate `purchases-ios-spm` into an iOS SwiftUI app without hardcoding secrets or breaking offline previews and tests.

## 1. Reconcile RevenueCat dashboard vs. repo state

Before writing code, compare the live RevenueCat project against the repository:

1. **Store apps**: Check whether only a Test Store exists or a real App Store app (`bundleId` + `.p8` key) is configured. Note Test Store is fine for local dev, but an App Store app is required before TestFlight.
2. **Entitlement ID**: Verify the exact entitlement identifier in RevenueCat matches the app and backend config. Pick one canonical ID before wiring.
3. **Products & Offering**: Check active products (`monthly`, `yearly`, `lifetime`, etc.) and the `default` offering packages (`$rc_monthly`, `$rc_annual`, `$rc_lifetime`).
4. **Paywall choice**: Decide between a custom native SwiftUI paywall (bound to `offering.availablePackages`) or RevenueCat's `PaywallView` (requires a published Paywall in the RevenueCat dashboard).

## 2. Install `purchases-ios-spm`

In Xcode (or `Package.swift`):
1. Add package `https://github.com/RevenueCat/purchases-ios-spm.git` (Up to Next Major Version, `5.x`).
2. Link `RevenueCat` to the app target.
3. Link `RevenueCatUI` only if using `PaywallView` or `CustomerCenterView`.

## 3. Keep API keys out of source control

Store the RevenueCat public SDK key in a gitignored `.xcconfig` (or Xcode environment/scheme config) and expose it via `Info.plist` (for example `REVENUECAT_API_KEY`). Read it from `Bundle.main.object(forInfoDictionaryKey: "REVENUECAT_API_KEY")` at runtime; never hardcode API keys, project IDs, or bundle IDs in Swift files.

## 4. Configure once at startup

Configure `Purchases` once during app launch or inside `BillingService.configure(userID:)`:

```swift
#if DEBUG
Purchases.logLevel = .debug
#endif

let builder = Configuration.Builder(withAPIKey: apiKey)
if let userID, !userID.isEmpty {
    builder.with(appUserID: userID)
}
Purchases.configure(with: builder.build())
```

Pass `nil` for `appUserID` when the user is signed out so RevenueCat manages an anonymous ID until sign-in.

## 5. Keep a `BillingService` protocol seam

Keep a `BillingService: Sendable` protocol (with `SubscriptionTier`, `SubscriptionEntitlement`, and `BillingError` domain types) so Xcode previews and unit tests use an offline mock/unconfigured implementation.

Implement `RevenueCatBillingService` conforming to `BillingService`:
- `currentEntitlement() async -> SubscriptionEntitlement`: fetch `try await Purchases.shared.customerInfo()` and map the active entitlement (`info.entitlements[entitlementID]?.isActive == true`). Fall back to `.unconfiguredFree` on error.
- `fetchCurrentOffering() async throws -> Offering?`: return `try await Purchases.shared.offerings().current`.
- `purchase(_ package: Package) async throws -> SubscriptionEntitlement`: call `try await Purchases.shared.purchase(package: package)`.
- `restorePurchases() async throws -> SubscriptionEntitlement`: call `try await Purchases.shared.restorePurchases()` and map the returned `CustomerInfo`.

### Error handling
- Check `result.userCancelled` (and `ErrorCode.purchaseCancelledError`) and treat cancellation as a silent/normal dismissal (`BillingError.cancelled`), not an error alert.
- Surface `networkError`, `storeProblemError`, and `purchaseNotAllowedError` with a short, retryable user message.
- On `restorePurchases()`, if the mapped entitlement is still free, show a clear message (`"No active purchase found."`).

## 6. Swift 6 `Sendable` + `@MainActor @Observable` `SubscriptionStore`

Use `@MainActor @Observable` (iOS 17+) to drive SwiftUI views and listen for live `CustomerInfo` updates:

```swift
@MainActor
@Observable
final class SubscriptionStore {
    var entitlement: SubscriptionEntitlement = .unconfiguredFree
    var currentOffering: Offering?
    var isLoading = false
    var errorMessage: String?

    private let billing: any BillingService
    private var updatesTask: Task<Void, Never>?

    init(billing: any BillingService) {
        self.billing = billing
    }

    func start() async {
        updatesTask?.cancel()
        updatesTask = Task {
            for await info in Purchases.shared.customerInfoStream {
                entitlement = map(info)
            }
        }
        await refresh()
    }
}
```

Ensure `SubscriptionStore` depends on `any BillingService` (and guard `customerInfoStream` when running in offline previews/tests) so SwiftUI previews and unit tests never hit the network or crash on an unconfigured `Purchases.shared`.

## 7. Optional `RevenueCatUI` views

- **Paywall**: Present `PaywallView()` in a `.sheet` with `.onPurchaseCompleted` / `.onRestoreCompleted` handlers, or gate features with `.presentPaywallIfNeeded(requiredEntitlementIdentifier: entitlementID)`.
- **Customer Center**: Add a Settings button with `.presentCustomerCenter(isPresented: $showCustomerCenter)` so subscribers can manage, cancel, restore, or request refunds without custom screens.

## 8. Verify

Before finishing:
1. Run the project's Swift linter/formatter (e.g. `swiftlint` / `swiftformat` if configured).
2. Build the iOS target (`xcodebuild build ...`) and ensure zero warnings/errors under Swift 6 concurrency checking.
3. Run unit tests (`xcodebuild test ...`) against the offline `BillingService` mock to verify purchase, cancellation, restore, and entitlement mapping.
4. Confirm no API keys or secrets appear in `git diff`.
