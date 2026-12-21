using System;
using Foundation;
using UIKit;
using CoreGraphics;
using ObjCRuntime;
namespace P2Binding {
 [BaseType(typeof(NSObject))]
 interface P2EngineBridge {
  [Export("cancel")] void Cancel();
  [Export("result")] int Result();
  [Export("fetch:")] void Fetch(Action<int> completion);
 }
 [BaseType(typeof(UIView))]
 interface P2MapView {
  [Export("initWithFrame:")] IntPtr Constructor(CGRect frame);
 }
}
