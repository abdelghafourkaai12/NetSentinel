import { useEffect, useState } from "react";
import {
  Activity, Shield, LayoutDashboard, Network, Radar,
  History, Settings, Search, Bell, RefreshCw,
  Server, ShieldAlert, ShieldCheck, AlertTriangle,
  ArrowUpRight, Play, LoaderCircle, Menu, X
} from "lucide-react";

import {
  ResponsiveContainer, PieChart, Pie, Cell, Tooltip
} from "recharts";

import {
  getHistory, discoverNetwork, runAssessment, getHealth, getReportUrl,
  type ScanHistory, type Finding, type Device, type RiskSummary,
} from "./services/api";

import "./App.css";

const COLORS = {
  High: "#ef4444",
  Medium: "#f59e0b",
  Low: "#3b82f6",
  Info: "#64748b",
};

type Tab = "overview" | "discovery" | "assessment" | "history";

const emptyRisk: RiskSummary = {
  High: 0, Medium: 0, Low: 0, Info: 0,
};

function App() {
  const [activeTab, setActiveTab] = useState<Tab>("overview");
  const [history, setHistory] = useState<ScanHistory[]>([]);
  const [devices, setDevices] = useState<Device[]>([]);
  const [findings, setFindings] = useState<Finding[]>([]);
  const [riskSummary, setRiskSummary] = useState<RiskSummary>(emptyRisk);
  const [network, setNetwork] = useState("192.168.28.0/24");
  const [target, setTarget] = useState("192.168.28.1");
  const [health, setHealth] = useState(false);
  const [loading, setLoading] = useState(false);
  const [message, setMessage] = useState("");
  const [mobileMenu, setMobileMenu] = useState(false);  const totalOpenPorts = history.reduce(
    (sum, scan) => sum + scan.total_open_ports, 0
  );

  const totalFindings = history.reduce(
    (sum, scan) => sum + scan.total_findings, 0
  );

  const riskData = [
    { name: "High", value: riskSummary.High },
    { name: "Medium", value: riskSummary.Medium },
    { name: "Low", value: riskSummary.Low },
    { name: "Info", value: riskSummary.Info },
  ].filter(item => item.value > 0);

  const refreshData = async () => {
    try {
      const [scans, status] = await Promise.all([
        getHistory(),
        getHealth(),
      ]);

      setHistory(scans);
      setHealth(status.status === "healthy");

      if (scans.length > 0) {
        setRiskSummary(scans[0].risk_summary);
      }
    } catch {
      setHealth(false);
      setMessage("Cannot connect to NetSentinel API.");
    }
  };

  useEffect(() => {
    void refreshData();
  }, []);

  const handleDiscovery = async () => {
    setLoading(true);
    setMessage("");

    try {
      const result = await discoverNetwork(network);
      setDevices(result.devices);
      setActiveTab("discovery");
      setMessage(`Discovery completed: ${result.total_devices} devices found.`);
    } catch (error: any) {
      setMessage(error.response?.data?.detail || "Discovery failed.");
    } finally {
      setLoading(false);
    }
  };

  const handleAssessment = async () => {
    setLoading(true);
    setMessage("");

    try {
      const result = await runAssessment(target);
      setFindings(result.findings);
      setRiskSummary(result.risk_summary);
      await refreshData();
      setActiveTab("assessment");
      setMessage(`Assessment completed successfully. Scan #${result.scan_id}`);
    } catch (error: any) {
      setMessage(error.response?.data?.detail || "Assessment failed.");
    } finally {
      setLoading(false);
    }
  };

  const navItems: { id: Tab; label: string; icon: typeof LayoutDashboard }[] = [
    { id: "overview", label: "Overview", icon: LayoutDashboard },
    { id: "discovery", label: "Network Discovery", icon: Network },
    { id: "assessment", label: "Risk Assessment", icon: ShieldAlert },
    { id: "history", label: "Scan History", icon: History },
  ];

  const showSeverity = (severity: string) => (
    <span className={`severity severity-${severity.toLowerCase()}`}>
      {severity}
    </span>
  );

  return (
    <div className="app-shell">
      {mobileMenu && <div className="mobile-overlay" onClick={() => setMobileMenu(false)} />}

      <aside className={`sidebar ${mobileMenu ? "sidebar-open" : ""}`}>
        <div className="brand">
          <div className="brand-icon"><Radar size={23} /></div>
          <div>
            <div className="brand-name">Net<span>Sentinel</span></div>
            <div className="brand-caption">SECURITY INTELLIGENCE</div>
          </div>
          <button className="mobile-close" onClick={() => setMobileMenu(false)}><X /></button>
        </div>

        <div className="workspace-label">WORKSPACE</div>

        <nav className="nav-list">
          {navItems.map(item => {
            const Icon = item.icon;
            return (
              <button
                key={item.id}
                className={`nav-item ${activeTab === item.id ? "nav-active" : ""}`}
                onClick={() => {
                  setActiveTab(item.id);
                  setMobileMenu(false);
                }}
              >
                <Icon size={18} />
                <span>{item.label}</span>
                {activeTab === item.id && <span className="nav-indicator" />}
              </button>
            );
          })}
        </nav>

        <div className="sidebar-bottom">
          <div className="engine-card">
            <div className="engine-icon"><Activity size={17} /></div>
            <div>
              <div className="engine-title">Scanning Engine</div>
              <div className="engine-status">
                <span className={`status-dot ${health ? "" : "status-off"}`} />
                {health ? "Engine online" : "API offline"}
              </div>
            </div>
          </div>
          <button className="nav-item settings-item">
            <Settings size={18} /><span>Settings</span>
          </button>
          <div className="sidebar-version">NETSENTINEL · MVP 1.0.0</div>
        </div>
      </aside>

      <main className="main-area">
        <header className="topbar">
          <div className="topbar-left">
            <button className="mobile-menu" onClick={() => setMobileMenu(true)}><Menu /></button>
            <div className="breadcrumb">Workspace <span>/</span> <strong>{navItems.find(n => n.id === activeTab)?.label}</strong></div>
          </div>
          <div className="topbar-right">
            <div className={`connection-pill ${health ? "" : "connection-off"}`}>
              <span className="status-dot" /> {health ? "System operational" : "API disconnected"}
            </div>
            <button className="icon-button" onClick={() => void refreshData()} title="Refresh"><RefreshCw size={17} /></button>
            <button className="icon-button" title="Notifications"><Bell size={17} /></button>
            <div className="avatar">NS</div>
          </div>
        </header>

        <div className="page-content">
          <div className="page-heading">
            <div>
              <div className="eyebrow"><span className="eyebrow-line" /> SECURITY OPERATIONS CENTER</div>
              <h1>
                {activeTab === "overview" && "Security Overview"}
                {activeTab === "discovery" && "Network Discovery"}
                {activeTab === "assessment" && "Risk Assessment"}
                {activeTab === "history" && "Scan History"}
              </h1>
              <p>
                {activeTab === "overview" && "Monitor your network security posture from one central workspace."}
                {activeTab === "discovery" && "Discover active devices across your authorized private network."}
                {activeTab === "assessment" && "Identify exposed services and review security recommendations."}
                {activeTab === "history" && "Review previously completed security assessments."}
              </p>
            </div>
            <div className="heading-date"><span className="status-dot" /> LIVE WORKSPACE</div>
          </div>

          {message && (
            <div className="notice">
              <span>{message}</span>
              <button onClick={() => setMessage("")}><X size={16} /></button>
            </div>
          )}

          {activeTab === "overview" && (
            <>
              <section className="stats-grid">
                <div className="stat-card">
                  <div className="stat-top"><span className="stat-label">Total Scans</span><div className="stat-icon purple"><Radar /></div></div>
                  <div className="stat-value">{history.length}</div>
                  <div className="stat-foot"><span className="stat-neutral">Stored in SQLite</span></div>
                </div>
                <div className="stat-card">
                  <div className="stat-top"><span className="stat-label">Open Ports</span><div className="stat-icon blue"><Network /></div></div>
                  <div className="stat-value">{totalOpenPorts}</div>
                  <div className="stat-foot"><span className="stat-neutral">Across saved scans</span></div>
                </div>
                <div className="stat-card">
                  <div className="stat-top"><span className="stat-label">Security Findings</span><div className="stat-icon orange"><AlertTriangle /></div></div>
                  <div className="stat-value">{totalFindings}</div>
                  <div className="stat-foot"><span className="stat-neutral">Assessment observations</span></div>
                </div>
                <div className="stat-card">
                  <div className="stat-top"><span className="stat-label">High Priority</span><div className="stat-icon red"><ShieldAlert /></div></div>
                  <div className="stat-value">{riskSummary.High}</div>
                  <div className="stat-foot"><span className="stat-neutral">Latest assessment</span></div>
                </div>
              </section>

              <section className="action-banner">
                <div className="action-banner-icon"><Shield size={25} /></div>
                <div className="action-banner-copy">
                  <h3>Run a security assessment</h3>
                  <p>Scan an authorized private host, detect open ports and evaluate exposure.</p>
                </div>
                <div className="action-banner-controls">
                  <input value={target} onChange={e => setTarget(e.target.value)} placeholder="192.168.28.1" />
                  <button className="primary-button" onClick={handleAssessment} disabled={loading}>
                    {loading ? <LoaderCircle className="spin" size={17} /> : <Play size={16} />}
                    Run scan
                  </button>
                </div>
              </section>

              <section className="dashboard-grid">
                <div className="panel risk-panel">
                  <div className="panel-heading">
                    <div><h3>Risk Distribution</h3><p>Latest assessment severity breakdown</p></div>
                    <span className="panel-tag">LATEST SCAN</span>
                  </div>
                  {riskData.length > 0 ? (
                    <div className="chart-layout">
                      <div className="donut-wrap">
                        <ResponsiveContainer width="100%" height="100%">
                          <PieChart>
                            <Pie data={riskData} dataKey="value" nameKey="name" innerRadius={67} outerRadius={91} paddingAngle={4} stroke="none">
                              {riskData.map(entry => <Cell key={entry.name} fill={COLORS[entry.name as keyof typeof COLORS]} />)}
                            </Pie>
                            <Tooltip contentStyle={{ background: "#151d2b", border: "1px solid #293449", borderRadius: 10, color: "#fff" }} />
                          </PieChart>
                        </ResponsiveContainer>
                        <div className="donut-center"><strong>{Object.values(riskSummary).reduce((a, b) => a + b, 0)}</strong><span>Findings</span></div>
                      </div>
                      <div className="legend-list">
                        {(["High", "Medium", "Low", "Info"] as const).map(level => (
                          <div className="legend-row" key={level}>
                            <span className="legend-dot" style={{ background: COLORS[level] }} />
                            <span>{level}</span><strong>{riskSummary[level]}</strong>
                          </div>
                        ))}
                      </div>
                    </div>
                  ) : <div className="empty-state"><ShieldCheck size={30} /><span>No assessment data yet</span></div>}
                </div>

                <div className="panel system-panel">
                  <div className="panel-heading"><div><h3>System Status</h3><p>Backend service connectivity</p></div><span className="panel-tag">API</span></div>
                  <div className="system-status-row">
                    <div className="system-status-icon"><Server /></div>
                    <div className="system-status-copy"><strong>NetSentinel API</strong><span>FastAPI · 127.0.0.1:8000</span></div>
                    <span className={`status-label ${health ? "online" : "offline"}`}>{health ? "Online" : "Offline"}</span>
                  </div>
                  <div className="system-status-row">
                    <div className="system-status-icon"><Radar /></div>
                    <div className="system-status-copy"><strong>Nmap Engine</strong><span>Network discovery & TCP scanning</span></div>
                    <span className="status-label online">Ready</span>
                  </div>
                  <div className="system-status-row">
                    <div className="system-status-icon"><History /></div>
                    <div className="system-status-copy"><strong>SQLite Storage</strong><span>Persistent scan history</span></div>
                    <span className="status-label online">Ready</span>
                  </div>
                </div>
              </section>

              <section className="panel table-panel">
                <div className="panel-heading">
                  <div><h3>Recent Scans</h3><p>Latest saved security assessments</p></div>
                  <button className="text-button" onClick={() => setActiveTab("history")}>View all <ArrowUpRight size={15} /></button>
                </div>
                <HistoryTable history={history.slice(0, 5)} />
              </section>
            </>
          )}

          {activeTab === "discovery" && (
            <section className="panel workspace-panel">
              <div className="panel-heading"><div><h3>Discover network devices</h3><p>Enter a private CIDR subnet you are authorized to scan.</p></div><div className="panel-icon"><Network /></div></div>
              <div className="scan-form">
                <label>NETWORK RANGE</label>
                <div className="scan-input-row">
                  <input value={network} onChange={e => setNetwork(e.target.value)} placeholder="192.168.28.0/24" />
                  <button className="primary-button" onClick={handleDiscovery} disabled={loading}>
                    {loading ? <LoaderCircle className="spin" /> : <Search size={17} />} Discover hosts
                  </button>
                </div>
              </div>
              <div className="result-heading"><h3>Discovered devices</h3><span>{devices.length} devices</span></div>
              {devices.length ? (
                <div className="table-scroll"><table><thead><tr><th>IP ADDRESS</th><th>HOSTNAME</th><th>MAC ADDRESS</th><th>VENDOR</th><th>STATUS</th></tr></thead>
                  <tbody>{devices.map(device => <tr key={device.ip}><td className="mono">{device.ip}</td><td>{device.hostname}</td><td className="mono">{device.mac || "—"}</td><td>{device.vendor}</td><td><span className="status-label online">{device.status}</span></td></tr>)}</tbody>
                </table></div>
              ) : <div className="empty-state"><Network size={30} /><span>Run a discovery scan to see devices here.</span></div>}
            </section>
          )}

          {activeTab === "assessment" && (
            <>
              <section className="panel workspace-panel">
                <div className="panel-heading"><div><h3>Assess a private host</h3><p>Scan common TCP ports and evaluate detected exposure.</p></div><div className="panel-icon"><ShieldAlert /></div></div>
                <div className="scan-form">
                  <label>TARGET IP ADDRESS</label>
                  <div className="scan-input-row">
                    <input value={target} onChange={e => setTarget(e.target.value)} placeholder="192.168.28.1" />
                    <button className="primary-button" onClick={handleAssessment} disabled={loading}>
                      {loading ? <LoaderCircle className="spin" /> : <Play size={17} />} Run assessment
                    </button>
                  </div>
                </div>
              </section>
              <section className="panel table-panel">
                <div className="panel-heading"><div><h3>Assessment Findings</h3><p>Rule-based exposure observations and recommendations</p></div><span className="panel-tag">{findings.length} FINDINGS</span></div>
                {findings.length ? (
                  <div className="findings-list">
                    {findings.map((finding, index) => (
                      <div className="finding-card" key={`${finding.ip}-${finding.port}-${index}`}>
                        <div className="finding-port"><strong>{finding.port}</strong><span>TCP</span></div>
                        <div className="finding-main"><div className="finding-title-row"><h4>{finding.title}</h4>{showSeverity(finding.severity)}</div><p>{finding.reason}</p><div className="recommendation"><ShieldCheck size={15} /><span>{finding.recommendation}</span></div><span className="finding-service">{finding.ip} · {finding.service}</span></div>
                      </div>
                    ))}
                  </div>
                ) : <div className="empty-state"><ShieldCheck size={30} /><span>Run an assessment to display findings.</span></div>}
                <p className="assessment-disclaimer">Rule-based assessment only. Findings indicate exposure and review priorities, not confirmed vulnerabilities.</p>
              </section>
            </>
          )}

          {activeTab === "history" && (
            <section className="panel table-panel">
              <div className="panel-heading"><div><h3>Assessment History</h3><p>All assessments saved in your local SQLite database</p></div><button className="icon-button" onClick={() => void refreshData()}><RefreshCw size={16} /></button></div>
              <HistoryTable history={history} />
            </section>
          )}

          <footer className="footer"><span>NETSENTINEL © 2026</span><span>Built for authorized security testing <span className="footer-dot">·</span> Local environment</span></footer>
        </div>
      </main>
    </div>
  );
}

function HistoryTable({ history }: { history: ScanHistory[] }) {
  if (!history.length) {
    return <div className="empty-state"><History size={30} /><span>No scans saved yet.</span></div>;
  }

  return (
    <div className="table-scroll">
      <table>
        <thead><tr><th>SCAN ID</th><th>TARGET</th><th>OPEN PORTS</th><th>FINDINGS</th><th>HIGH</th><th>DATE</th><th>STATUS</th><th>REPORTS</th></tr></thead>
        <tbody>
          {history.map(scan => (
            <tr key={scan.id}>
              <td className="mono">#{scan.id}</td>
              <td className="mono">{scan.target}</td>
              <td>{scan.total_open_ports}</td>
              <td>{scan.total_findings}</td>
              <td><span className="high-count">{scan.risk_summary.High}</span></td>
              <td>{new Date(scan.created_at).toLocaleString()}</td>
              <td><span className="status-label online">Completed</span></td>
              <td>
                <div className="report-links">
                  <a href={getReportUrl(scan.id, "json")}>JSON</a>
                  <a href={getReportUrl(scan.id, "csv")}>CSV</a>
                  <a href={getReportUrl(scan.id, "html")}>HTML</a>
                  <a href={getReportUrl(scan.id, "excel")}>EXCEL</a>
                </div>
              </td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}

export default App;
