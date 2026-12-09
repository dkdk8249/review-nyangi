using System.Windows;
using PipeFlowCalc.Services;
using PipeFlowCalc.ViewModels;

namespace PipeFlowCalc;

public partial class App : Application
{
    private void OnStartup(object sender, StartupEventArgs e)
    {
        IHydraulicsService hydraulics = new HydraulicsService();
        var window = new MainWindow
        {
            DataContext = new MainViewModel(hydraulics)
        };
        window.Show();
    }
}
