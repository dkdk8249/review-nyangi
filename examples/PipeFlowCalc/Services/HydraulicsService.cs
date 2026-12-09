using System;

namespace PipeFlowCalc.Services;

public class HydraulicsService : IHydraulicsService
{
    public double Velocity(double diameterMm, double flowLps)
    {
        double d = diameterMm / 1000.0;          // mm -> m
        double q = flowLps / 1000.0;             // L/s -> m3/s
        double area = Math.PI * d * d / 4.0;     // m2
        return q / area;                         // m/s
    }
}
