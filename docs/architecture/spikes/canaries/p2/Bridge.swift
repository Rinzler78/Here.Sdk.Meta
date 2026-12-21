import Foundation
#if canImport(UIKit)
import UIKit
@objc(P2MapView) public final class P2MapView: UIView {}
#endif

// Pure Swift class deliberately not visible in an Objective-C header.
public final class SyntheticEngine {
    private var cancelled = false
    public init() {}
    public func cancel() { cancelled = true }
    public func result() -> Int32 { cancelled ? -1 : 42 }
}

@objc(P2EngineBridge) public final class P2EngineBridge: NSObject {
    private let engine = SyntheticEngine()
    @objc public func cancel() { engine.cancel() }
    @objc public func result() -> Int32 { engine.result() }
    @objc public func fetch(_ completion: @escaping (Int32) -> Void) {
        DispatchQueue.main.async { completion(self.engine.result()) }
    }
}

@_cdecl("p2_create") public func create() -> UnsafeMutableRawPointer {
    Unmanaged.passRetained(SyntheticEngine()).toOpaque()
}
@_cdecl("p2_cancel") public func cancel(_ handle: UnsafeMutableRawPointer) {
    Unmanaged<SyntheticEngine>.fromOpaque(handle).takeUnretainedValue().cancel()
}
@_cdecl("p2_result") public func result(_ handle: UnsafeMutableRawPointer) -> Int32 {
    Unmanaged<SyntheticEngine>.fromOpaque(handle).takeUnretainedValue().result()
}
@_cdecl("p2_release") public func release(_ handle: UnsafeMutableRawPointer) {
    Unmanaged<SyntheticEngine>.fromOpaque(handle).release()
}
public func swiftIncrement(_ input: Int32) -> Int32 { input + 1 }
