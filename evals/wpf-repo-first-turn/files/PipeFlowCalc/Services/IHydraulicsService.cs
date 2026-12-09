namespace PipeFlowCalc.Services;

public interface IHydraulicsService
{
    /// <summary>원형 만관 기준 평균 유속(m/s)</summary>
    double Velocity(double diameterMm, double flowLps);
}
