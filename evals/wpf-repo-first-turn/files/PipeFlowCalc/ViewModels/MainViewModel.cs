using PipeFlowCalc.Commands;
using PipeFlowCalc.Services;

namespace PipeFlowCalc.ViewModels;

public class MainViewModel : ViewModelBase
{
    private readonly IHydraulicsService _hydraulics;
    private double _diameterMm = 200;
    private double _flowLps = 30;
    private string _velocityText = "";
    private string _warning = "";

    public MainViewModel(IHydraulicsService hydraulics)
    {
        _hydraulics = hydraulics;
        CalculateCommand = new RelayCommand(Calculate, CanCalculate);
    }

    public double DiameterMm
    {
        get => _diameterMm;
        set => SetProperty(ref _diameterMm, value);
    }

    public double FlowLps
    {
        get => _flowLps;
        set => SetProperty(ref _flowLps, value);
    }

    public string VelocityText
    {
        get => _velocityText;
        private set => SetProperty(ref _velocityText, value);
    }

    public string Warning
    {
        get => _warning;
        private set => SetProperty(ref _warning, value);
    }

    public RelayCommand CalculateCommand { get; }

    private bool CanCalculate() => DiameterMm > 0 && FlowLps >= 0;

    private void Calculate()
    {
        double v = _hydraulics.Velocity(DiameterMm, FlowLps);
        VelocityText = $"유속: {v:F2} m/s";
        Warning = v switch
        {
            < 0.3 => "유속이 너무 느려 침전 우려가 있습니다",
            > 3.0 => "유속이 너무 빨라 관 마모 우려가 있습니다",
            _ => ""
        };
    }
}
