#import <Foundation/Foundation.h>
#import "P2Bridge-Swift.h"
int main(void) {
  @autoreleasepool {
    P2EngineBridge *engine = [[P2EngineBridge alloc] init];
    if ([engine result] != 42) return 1;
    __block int32_t result = 0;
    [engine fetch:^(int32_t value){ result = value; }];
    [engine cancel];
    NSDate *deadline = [NSDate dateWithTimeIntervalSinceNow:2];
    while (result == 0 && [deadline timeIntervalSinceNow] > 0) {
      [[NSRunLoop mainRunLoop] runUntilDate:[NSDate dateWithTimeIntervalSinceNow:0.01]];
    }
    if (result != -1) return 2;
    void *handle = p2_create();
    if (p2_result(handle) != 42) return 3;
    p2_cancel(handle);
    if (p2_result(handle) != -1) return 4;
    p2_release(handle);
    NSLog(@"PASS ObjC async cancel and C handle ownership");
  }
  return 0;
}
