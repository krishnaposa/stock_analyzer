import ScannerPanel from '../features/scanner/ScannerPanel'
import PortfolioPanel from '../features/portfolio/PortfolioPanel'
import WorkflowPanel from '../features/workflow/WorkflowPanel'

export default function DashboardPage() {
  return (
    <div style={{ padding: 24, fontFamily: 'Arial' }}>
      <h1>Alpha Workstation</h1>

      <ScannerPanel />
      <PortfolioPanel />
      <WorkflowPanel />
    </div>
  )
}
