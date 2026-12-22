# ADR-M-0004 — Native SDK integration and supported framework matrix

- **Status:** accepted
- **Date:** 2026-12-21
- **Deciders:** @rinzler78

## Context

Bindings provide access to the existing native vendor SDK. Earlier design assumed Objective Sharpie could directly translate the HERE iOS framework, one HERE version per platform and all native binaries inside the binding packages. The owner chose lightweight packages, current .NET and the highest usable Xamarin chain.

## Decision

- Produce faithful, exhaustive projections of the licensed Explore API before stable release, with justified exclusions. Native wrappers own resources, subscriptions, SDK lifecycle, async/cancellation where supported and an idiomatic C# surface while retaining explicit access to native objects. They reference only their own binding inside the ecosystem.
- Target `netstandard2.0` where required for Xamarin and portable consumers, plus .NET 10 LTS and .NET 11 where applicable. Modern applications target .NET 11 if compatibility tests pass, with .NET 10 as the per-platform fallback until a subsequent successful canary. Use the final Xamarin.Android 13.2.2.0 chain (compile API 33, app target API 34 only where verified), final Xamarin.iOS release compatible with Xcode 15, and Xamarin.Forms 5.0.0.2612.
- Provision the declared environment automatically through the repository's `setup-env`. A compatible host receives pinned SDKs, workloads, tools, Xcode and required simulators. The .NET 11 Apple profile initially requires Xcode 27.2 or a pinned compatible successor; the frozen Xamarin runner retains Xcode 15.4. Use per-profile selection; expose external OS/hardware, authentication, licence and privilege prerequisites explicitly. A missing installable component is resolved through provisioning before considering fallback.
- Pin separate compatible HERE artifacts for modern and Xamarin targets; do not assume one version across generations. Use stable platform optimizations, qualifying experimental alternatives separately.
- Target NuGet packages containing the managed binding and build integration assets, with native vendor archives acquired independently from authorized channels. Validate Android's authenticated Maven retrieval, iOS portal acquisition automation, version/checksum/cache/lock and native linking for direct and transitive consumers in P.1 before finalizing packaging.
- Validate the Swift interoperability approach in P.2, including both generations and representative callbacks, rendering, lifecycle and cancellation. The baseline and generator follow the proven interface; the original Swift SDK cannot be assumed to provide Objective-C headers.

## Consequences

Framework availability is not a compatibility result. Modern or legacy artifacts may need different API exclusions and toolchain constraints. Android Artifactory requires separate acquisition credentials and iOS automated acquisition has not been proven. Record the applicable distribution rights before publishing. See [Xamarin policy](https://dotnet.microsoft.com/en-us/platform/support/policy/xamarin), [Android API 34 distinction](https://github.com/dotnet/android/issues/9400), [iOS version change](https://docs.here.com/here-sdk/v4.27.3-0/docs/ios-readme), [Android acquisition](https://docs.here.com/here-sdk/docs/android-integrate-here-sdk), [iOS acquisition](https://docs.here.com/here-sdk/docs/ios-integrate-here-sdk) and [Swift interop constraint](https://docs.here.com/here-sdk/docs/ios-key-concepts).
