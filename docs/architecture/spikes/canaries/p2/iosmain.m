#import <UIKit/UIKit.h>
#import <P2Bridge-Swift.h>
int main(void) {
 @autoreleasepool {
  P2MapView *map = [[P2MapView alloc] initWithFrame:CGRectZero];
  P2EngineBridge *engine = [[P2EngineBridge alloc] init];
  [engine fetch:^(int32_t result){ NSLog(@"%d %@", result, map); }];
  [engine cancel];
  return [engine result] == -1 ? 0 : 1;
 }
}
