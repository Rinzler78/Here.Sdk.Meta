# Foundation feasibility — first evidence

Date: 2026-12-21. Four investigations started against the accepted foundation.
All four tasks remain open. The canaries use synthetic inputs and carry no HERE
SDK binary, credential, real position or production implementation.

## P.1 — native acquisition and lightweight packages

**Partial pass: transport; acquisition and linking pending.**

The [Android integration guide](https://docs.here.com/here-sdk/docs/android-integrate-here-sdk)
documents an authenticated Artifactory repository, using the platform username
and access token, distinct from application credentials. The Explore Java bundle
is `com.here.here-sdk.java.bundles:here-sdk-explore`. The modern Maven acquisition
was introduced in the 4.27 series; the availability of older Xamarin-compatible
releases via Maven remains unproved. The [iOS integration guide](https://docs.here.com/here-sdk/docs/ios-integrate-here-sdk)
documents authorized manual acquisition from the SDK portal. A supported
non-interactive iOS mechanism is still unconfirmed.

The [transport canary](canaries/p1-transport.py) uses a local NuGet feed, .NET SDK
10.0.403 and a synthetic archive. Execute with Python 3 and the pinned SDK.
It creates an isolated temporary workspace. Observed outcomes:

| Experiment | Outcome |
|---|---|
| Inspect package | Only buildTransitive targets and metadata; bridge contains managed DLL and metadata |
| Direct and indirect references | Restore and build exit 0; identical archive bytes in both outputs |
| Warm cache | Both consumers build without network sources |
| Missing cache | Build exit 1, CANARY001, even with stale prior output |
| Corrupted cache | Build exit 1, CANARY002 |
| Restored cache | Rebuild exit 0 |

The mechanism proves conditional delivery and checksum validation, not native
linking. The next experiment requires authorized acquisition access and separately
pinned archives. Verify the complete NuGet and managed DLL resources, final
APK/IPA, cold and warm cache, direct and indirect references, legacy MSBuild,
and concurrent cache population. The
[AndroidMavenLibrary documentation](https://learn.microsoft.com/en-us/dotnet/android/binding-libs/advanced-concepts/android-maven-library)
restricts that mechanism to unauthenticated repositories. The
[NuGet MSBuild asset convention](https://learn.microsoft.com/en-us/nuget/concepts/msbuild-props-and-targets)
supports buildTransitive. Confirm the distribution rights for the independent
managed projection and acquisition mechanism with HERE before publication.
[Platform terms](https://legal.here.com/us-en/terms/here-platform-terms) are
the starting point; they do not establish this specific distribution permission.

## P.2 — Swift interoperability

**Partial pass: synthetic bridge build and link; real SDK and runtime pending.**

HERE's [iOS key concepts](https://docs.here.com/here-sdk/docs/ios-key-concepts)
state that its Swift API is unavailable directly to Objective-C.
[Native library interop](https://learn.microsoft.com/en-us/dotnet/communitytoolkit/maui/native-library-interop/)
describes a Swift wrapper. [Swift ABI support](https://learn.microsoft.com/en-us/dotnet/standard/native-interop/abi-support)
requires modern .NET and is not a common Xamarin mechanism.

The [bridge sources](canaries/p2/) retain the synthetic Swift class, Objective-C
facade, C ABI handles, callbacks, iOS view, managed clients and legacy binding
definition. On macOS 15.8.1 x86_64:

- Xcode 26.3 / Swift 6.2.4 and Xcode 15.4 / Swift 5.10 compiled the bridge for
  arm64 iPhoneOS and x86_64 iPhoneSimulator; four Objective-C iOS client links
  succeeded and `otool -L` confirmed the dependency.
- The macOS Objective-C executable verified asynchronous callback, cancellation,
  and C handle ownership. The .NET 10 client verified C ABI ownership and a
  primitive Swift ABI call.
- Xamarin.iOS 16.4.0.23 bgen generated the assembly from a hand-authored definition;
  mtouch built a simulator application and its executable linked the bridge.
  The dylib used an absolute temporary path, so this is not deployable packaging.
- The installed Objective Sharpie 3.4 failed on iOS 17.5 Foundation headers.
  Do not depend on Sharpie to generate the final bridge API.

To replay the macOS caller, copy the P.2 source folder to a disposable directory,
use the selected Xcode toolchain and pinned .NET SDK, then run:

```bash
swiftc -module-cache-path "$PWD/ModuleCache" -emit-library -emit-module \
  -module-name P2Bridge -emit-objc-header-path P2Bridge-Swift.h \
  Bridge.swift -o libP2Bridge.dylib
clang -fmodules-cache-path="$PWD/ObjCModuleCache" -fobjc-arc -fblocks \
  -framework Foundation main.m -L. -lP2Bridge \
  -Wl,-rpath,@loader_path -o objc-canary
./objc-canary
dotnet build
P2_BRIDGE="$PWD/libP2Bridge.dylib" dotnet run --no-build
```

Candidate: a version-specific Swift facade with Objective-C-compatible views
and callbacks, using explicit C ABI handles where appropriate. Test the actual
HERE version, representative native types and lifecycle, modern managed binding,
proper embedded signing/linking, simulator and device execution, and cancellation
using authorized SDK artifacts. The synthetic direct Swift primitive call does not
prove complex Swift ABI support.

## P.3 — simulated guidance

**Partial pass: synthetic progression; release decision remains gated.**

The [routing guidance guide](https://docs.here.com/routing/docs/routing-v8-guidance)
documents customer-developed turn-by-turn guidance and route action offsets.
[Instructions](https://docs.here.com/routing/docs/routing-v8-instructions-display)
can be returned with the route. Native HERE guidance requires the Navigate
edition. [SDK comparison](https://www.here.com/developer/here-sdks).

The [Base Plan restrictions](https://www.here.com/get-started/pricing/base-plan-restrictions)
exclude asset management and define assets broadly, including people and vehicles.
Confirm that an entirely simulated fictional route and position sequence, reroute
requests and publication of a reusable implementation are permitted under the
actual account agreement. Use only synthetic public fixtures.
[Platform terms](https://legal.here.com/us-en/terms/here-platform-terms) and
[pricing](https://www.here.com/get-started/pricing) apply. The actual account's
entitlements and quota have not been verified. No live HERE call was made.

Replay [the synthetic canary](canaries/p3/) with SDK 10.0.403:

```bash
dotnet restore --configfile NuGet.Config
dotnet build -c Release --no-restore
dotnet run -c Release --no-build --no-restore
```

Actual result: Release build zero warnings and errors; 12/12 assertions passed
on .NET 10.0.14. Tests cover segment projection, maneuver progression,
monotonic jitter, threshold hysteresis, frozen progress while deviating,
one reroute request per deviation, recovery and arrival. Cartesian synthetic
coordinates only; geodesic accuracy, intersecting routes, real route response
decoding, quota and entitlements remain open. The optional Navigation packages
remain deferred.

## P.4 — framework and workload compatibility

**Partial pass: portable and modern .NET 10 platform library compilation.**

| Canary | Observed result |
|---|---|
| Console .NET 10.0.403 | Build and run, runtime 10.0.14 |
| Console .NET 11.0.100-preview.2.26159.112 | Build and run, runtime 11.0.0 |
| Multi-target portable library (preview and stable SDK) | netstandard2.0, net10.0, net11.0 all built with zero warnings/errors |
| Console .NET 11.0.101 stable | Build and run, runtime 11.0.1 |
| .NET 10.0.100 Android library | Built after restoring reference assets from nuget.org |
| .NET 10.0.100 iOS library | Built after restoring reference assets from nuget.org |
| .NET 10.0.100 Mac Catalyst library | Built after restoring reference assets from nuget.org |

The mobile canaries used a basic SDK-style class library with a single
public class targeting each platform and no HERE dependency. The portable
canary used `<TargetFrameworks>netstandard2.0;net10.0;net11.0</TargetFrameworks>`
with one public class. The installed .NET 10.0.100 workload set 10.0.101.1
contains MAUI Android, iOS and Mac Catalyst. The .NET 10.0.403 and .NET 11
preview SDKs list no installed workloads. The official SDK 11.0.101 released
December 8, 2026 was downloaded to an isolated temporary directory using the
release metadata and verified by SHA-512 before extraction. It also lists no
installed workloads; portable compilation and execution succeed as shown above.
[Microsoft SDK download](https://dotnet.microsoft.com/en-us/download/dotnet/11.0).

Stable .NET 11 iOS and Mac Catalyst require Xcode 27.2 or newer for the initial
release and macOS 26.6 or newer. This host is macOS 15.8.1 and Xcode 26.3.
[Apple workload release notes](https://github.com/dotnet/macios/wiki/.NET-11-release-notes).
The stable Android workload defaults to API 37; the host has SDK platforms
30, 33, 34, 35 and 36, and JDK 22, 17, 11 and 8. Provision API 37 and a
supported JDK 21 or 25 before testing the Android app.
[Android release notes](https://github.com/dotnet/android/releases).
Use the .NET 10 fallback on the current incompatible Apple host until a compatible execution host is available. The next implementation of `setup-env` (1.10l) must automatically provision API 37, a supported JDK, SDKs/workloads and the pinned Xcode version on compatible hosts. Missing installable components alone do not justify fallback. .NET 11 remains the desired target and the modern portable library target. The host has Xamarin.Android 13.2.2.0, Xamarin.iOS 16.4.0.23,
Mono MSBuild 16.10.1 and Xcode 15.4 alongside Xcode 26.3. The Xamarin.iOS
synthetic link evidence is recorded under P.2. Windows, actual MAUI applications,
simulator/device launch and compatibility with separately pinned HERE releases
remain to be tested. No global workload installation or SDK selection was changed.

## Next gates

- P.1 needs authorized platform download access and permission confirmation;
  P.2 needs the acquired, licensed current and legacy iOS artifacts.
- P.3 can refine the synthetic engine but requires account-specific entitlement
  confirmation before enabling the deferred scope or making live calls.
- P.4 proceeds with stable SDK/workload selection, full mobile and desktop
  application builds, legacy SDK compatibility and actual execution.
