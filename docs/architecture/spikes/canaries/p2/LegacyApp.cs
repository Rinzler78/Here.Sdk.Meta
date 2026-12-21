using Foundation;
using UIKit;
using P2Binding;
using CoreGraphics;
[Register("AppDelegate")]
public class AppDelegate : UIApplicationDelegate {
 public override bool FinishedLaunching(UIApplication application, NSDictionary options) {
  var map = new P2MapView(CGRect.Empty);
  var engine = new P2EngineBridge();
  engine.Fetch(result => { System.Console.WriteLine(result); });
  engine.Cancel();
  return true;
 }
}
public class LegacyApp { static void Main(string[] args) { UIApplication.Main(args, null, "AppDelegate"); } }
