using System.Runtime.InteropServices;

var route = new[] { new Point(0, 0), new Point(100, 0), new Point(100, 100) };
var guidance = new Guidance(route, [0, 100, 200]);
int passed = 0;
void Check(string name, bool condition)
{
    if (!condition)
        throw new Exception($"FAIL {name}");
    Console.WriteLine($"PASS {name}");
    passed++;
}

var start = guidance.Update(new(40, 2));
Check("project sample onto first segment", Math.Abs(start.Progress - 40) < 0.001 && Math.Abs(start.Distance - 2) < 0.001);
Check("next maneuver before corner", start.Maneuver == 1);
var jitter = guidance.Update(new(35, 1));
Check("backward jitter does not regress progression", jitter.Progress == start.Progress);
var afterTurn = guidance.Update(new(102, 30));
Check("corner changes next maneuver", afterTurn.Progress == 130 && afterTurn.Maneuver == 2);
var firstDeviation = guidance.Update(new(130, 45));
Check("one out-of-corridor sample does not trigger", !firstDeviation.OffRoute && !firstDeviation.RerouteRequested);
Check("off-corridor progress freezes", firstDeviation.Progress == 130);
var secondDeviation = guidance.Update(new(130, 50));
Check("two samples beyond outer threshold request reroute", secondDeviation.OffRoute && secondDeviation.RerouteRequested);
var deadband = guidance.Update(new(116, 55));
Check("hysteresis holds deviation in deadband", deadband.OffRoute && !deadband.RerouteRequested);
var firstRecovery = guidance.Update(new(104, 60));
Check("one in-corridor sample does not recover", firstRecovery.OffRoute);
var secondRecovery = guidance.Update(new(103, 65));
Check("two inner-threshold samples recover", !secondRecovery.OffRoute && secondRecovery.Progress == 165);
var arrival = guidance.Update(new(100, 100));
Check("arrival exhausts maneuvers", arrival.Progress == 200 && arrival.Maneuver == -1);
var resumedDeviation = guidance.Update(new(140, 80));
var newDeviation = guidance.Update(new(140, 85));
Check("next deviation can request again", !resumedDeviation.RerouteRequested && newDeviation.RerouteRequested);
Console.WriteLine($"{passed}/12 passed; runtime {RuntimeInformation.FrameworkDescription}");

readonly record struct Point(double X, double Y);
readonly record struct Snapshot(double Progress, double Distance, int Maneuver, bool OffRoute, bool RerouteRequested);
sealed class Guidance(Point[] polyline, double[] maneuverOffsets)
{
    private double progress;
    private bool offRoute;
    private int outside;
    private int inside;

    public Snapshot Update(Point position)
    {
        double nearest = double.PositiveInfinity;
        double projected = 0;
        double prefix = 0;
        for (int i = 1; i < polyline.Length; i++)
        {
            Point start = polyline[i - 1], end = polyline[i];
            double dx = end.X - start.X, dy = end.Y - start.Y;
            double length = Math.Sqrt(dx * dx + dy * dy);
            if (length == 0)
                continue;
            double t = Math.Clamp(((position.X - start.X) * dx + (position.Y - start.Y) * dy) / (length * length), 0, 1);
            double ex = position.X - (start.X + t * dx), ey = position.Y - (start.Y + t * dy);
            double distance = Math.Sqrt(ex * ex + ey * ey);
            if (distance < nearest)
            {
                nearest = distance;
                projected = prefix + t * length;
            }
            prefix += length;
        }

        bool reroute = false;
        if (!offRoute)
        {
            outside = nearest > 25 ? outside + 1 : 0;
            if (outside >= 2)
            {
                offRoute = true;
                reroute = true;
                outside = 0;
            }
        }
        else
        {
            inside = nearest < 10 ? inside + 1 : 0;
            if (inside >= 2)
            {
                offRoute = false;
                inside = 0;
            }
        }
        if (!offRoute && nearest <= 25)
            progress = Math.Max(progress, projected);

        int next = Array.FindIndex(maneuverOffsets, offset => offset > progress);
        return new(progress, nearest, next, offRoute, reroute);
    }
}
