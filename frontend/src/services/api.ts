import axios from "axios";

const API_BASE_URL = "http://127.0.0.1:8000/api/v1";

const api = axios.create({
  baseURL: API_BASE_URL,
  timeout: 120000,
});

export interface Device {
  ip: string;
  mac: string | null;
  hostname: string;
  status: string;
  vendor: string;
}

export interface Finding {
  ip: string;
  port: number;
  service: string;
  severity: "High" | "Medium" | "Low" | "Info";
  title: string;
  reason: string;
  recommendation: string;
}

export interface RiskSummary {
  High: number;
  Medium: number;
  Low: number;
  Info: number;
}

export interface Assessment {
  scan_id: number;
  target: string;
  total_open_ports: number;
  total_findings: number;
  risk_summary: RiskSummary;
  findings: Finding[];
  created_at: string;
}

export interface ScanHistory {
  id: number;
  target: string;
  total_open_ports: number;
  total_findings: number;
  risk_summary: RiskSummary;
  created_at: string;
}

export const getHistory = async (): Promise<ScanHistory[]> => {
  const response = await api.get("/scans/history");
  return response.data.scans;
};

export const discoverNetwork = async (network: string) => {
  const response = await api.post("/scans/discovery", { network });
  return response.data;
};

export const runAssessment = async (
  target: string,
  top_ports = 100
): Promise<Assessment> => {
  const response = await api.post("/scans/assessment", {
    target,
    top_ports,
  });
  return response.data;
};

export const getHealth = async () => {
  const response = await axios.get("http://127.0.0.1:8000/api/v1/health");
  return response.data;
};

export default api;


export const getReportUrl = (
  scanId: number,
  format: ReportFormat
): string => {
  return `${API_BASE_URL}/reports/scan/${scanId}/${format}`;
};


export const downloadReport = async (
  scanId: number,
  format: ReportFormat
): Promise<void> => {
  const response = await api.get(
    `/reports/scan/${scanId}/${format}`,
    { responseType: "blob" }
  );

  const blob = new Blob([response.data]);
  const url = window.URL.createObjectURL(blob);
  const link = document.createElement("a");

  const extension = format === "excel" ? "xlsx" : format;
  const suffix = format === "html" ? "-report" : "";

  link.href = url;
  link.download = `netsentinel-scan-${scanId}${suffix}.${extension}`;

  document.body.appendChild(link);
  link.click();
  link.remove();

  window.URL.revokeObjectURL(url);
};

export type ReportFormat = "json" | "csv" | "html" | "excel";
