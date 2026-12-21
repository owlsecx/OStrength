

from .deps import csv, datetime, io, json
from .constants import APP_NAME, DEV, SITE, VERSION, YEAR

# ═══════════════════════════════════════════════════════════════════════════════
#  EXPORT ENGINE
# ═══════════════════════════════════════════════════════════════════════════════

class ResultExporter:
    """Export analysis results to TXT / JSON / CSV / HTML."""

    @staticmethod
    def to_txt(password: str, level: str, checks: list, meta: dict) -> str:
        ts = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        lines = [
            "=" * 62,
            f"  {APP_NAME} {VERSION}  —  {SITE}",
            f"  Password Strength Analysis Report",
            f"  Generated: {ts}",
            "=" * 62,
            f"  Password   : {'*' * len(password)}  ({len(password)} chars)",
            f"  Result     : {level}",
            f"  Entropy    : {meta.get('entropy_bits', 0):.1f} bits  ({meta.get('entropy_grade', '')})",
            f"  Charset    : {meta.get('charset_size', 0)} characters",
            f"  Failed     : {meta.get('fails', 0)} criteria",
            "-" * 62,
            "  CRACK TIME ESTIMATES",
            f"  Online  (100/s)        : {meta.get('online_time', 'N/A')}",
            f"  Offline GPU (10B/s)    : {meta.get('offline_time', 'N/A')}",
            f"  GPU Cluster (10T/s)    : {meta.get('cluster_time', 'N/A')}",
            "-" * 62,
            "  CRITERIA BREAKDOWN",
        ]
        for c in checks:
            status = "PASS" if c["ok"] else "FAIL"
            lines.append(f"  [{status}]  {c['criterion']:<30}  {c['details']}")
        lines += ["-" * 62, "  RECOMMENDATIONS"]
        for n in meta.get("notes", []):
            lines.append(f"  •  {n}")
        lines += ["=" * 62, f"  Report by {DEV}  —  {SITE}", "=" * 62]
        return "\n".join(lines)

    @staticmethod
    def to_json(password: str, level: str, checks: list, meta: dict) -> str:
        data = {
            "tool": APP_NAME,
            "version": VERSION,
            "timestamp": datetime.datetime.now().isoformat(),
            "password_length": len(password),
            "password_masked": "*" * len(password),
            "result": {
                "level": level,
                "entropy_bits": round(meta.get("entropy_bits", 0), 2),
                "entropy_grade": meta.get("entropy_grade", ""),
                "charset_size": meta.get("charset_size", 0),
                "failed_criteria": meta.get("fails", 0),
            },
            "crack_time": {
                "online_100ps":      meta.get("online_time",  "N/A"),
                "offline_10bps":     meta.get("offline_time", "N/A"),
                "cluster_10tps":     meta.get("cluster_time", "N/A"),
            },
            "char_distribution": meta.get("distribution", {}),
            "criteria": checks,
            "recommendations": meta.get("notes", []),
        }
        return json.dumps(data, indent=2, ensure_ascii=False)

    @staticmethod
    def to_csv(password: str, level: str, checks: list, meta: dict) -> str:
        out = io.StringIO()
        w = csv.writer(out)
        w.writerow(["Field", "Value"])
        w.writerow(["Tool", APP_NAME])
        w.writerow(["Version", VERSION])
        w.writerow(["Timestamp", datetime.datetime.now().isoformat()])
        w.writerow(["Password_Length", len(password)])
        w.writerow(["Result", level])
        w.writerow(["Entropy_Bits", f"{meta.get('entropy_bits', 0):.2f}"])
        w.writerow(["Entropy_Grade", meta.get("entropy_grade", "")])
        w.writerow(["Charset_Size", meta.get("charset_size", 0)])
        w.writerow(["Failed_Criteria", meta.get("fails", 0)])
        w.writerow(["Online_Crack", meta.get("online_time", "N/A")])
        w.writerow(["Offline_Crack", meta.get("offline_time", "N/A")])
        w.writerow(["Cluster_Crack", meta.get("cluster_time", "N/A")])
        w.writerow([])
        w.writerow(["Criterion", "Status", "Details"])
        for c in checks:
            w.writerow([c["criterion"], "PASS" if c["ok"] else "FAIL", c["details"]])
        w.writerow([])
        w.writerow(["Recommendations"])
        for n in meta.get("notes", []):
            w.writerow([n])
        return out.getvalue()

    @staticmethod
    def to_html(password: str, level: str, checks: list, meta: dict) -> str:
        ts   = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        clr  = {"STRONG": "#3fb950", "MEDIUM": "#e3b341",
                 "WEAK": "#f85149", "CRITICAL": "#ff0033"}.get(level, "#8b949e")

        rows = ""
        for c in checks:
            sc = "#3fb950" if c["ok"] else "#f85149"
            st = "✔ PASS" if c["ok"] else "✘ FAIL"
            rows += (f"<tr><td>{c['criterion']}</td>"
                     f"<td style='color:{sc};font-weight:bold'>{st}</td>"
                     f"<td>{c['details']}</td></tr>\n")

        rec_html = "".join(f"<li>{n}</li>" for n in meta.get("notes", []))

        dist = meta.get("distribution", {})
        dist_rows = "".join(
            f"<tr><td>{k.capitalize()}</td><td>{v}</td></tr>"
            for k, v in dist.items()
        )

        return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{APP_NAME} {VERSION} — Analysis Report</title>
<style>
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  body {{ background: #0d1117; color: #e6edf3; font-family: 'Consolas', monospace;
          padding: 32px; line-height: 1.6; }}
  .container {{ max-width: 900px; margin: auto; }}
  .header {{ border-bottom: 1px solid #30363d; padding-bottom: 16px; margin-bottom: 24px; }}
  .header h1 {{ color: #39c5cf; font-size: 2em; }}
  .header p  {{ color: #8b949e; margin-top: 4px; }}
  .badge {{ display: inline-block; padding: 8px 28px; border-radius: 6px;
            font-size: 1.4em; font-weight: bold; color: {clr};
            border: 2px solid {clr}; margin: 16px 0; letter-spacing: 2px; }}
  .card {{ background: #161b22; border: 1px solid #30363d; border-radius: 8px;
           padding: 20px; margin-bottom: 20px; }}
  .card h2 {{ color: #e3b341; font-size: 0.85em; letter-spacing: 1px;
              text-transform: uppercase; margin-bottom: 12px; border-bottom: 1px solid #30363d; padding-bottom: 6px; }}
  table {{ width: 100%; border-collapse: collapse; }}
  th {{ background: #21262d; color: #39c5cf; padding: 8px 12px; text-align: left;
        font-size: 0.8em; text-transform: uppercase; }}
  td {{ padding: 7px 12px; border-bottom: 1px solid #21262d; font-size: 0.88em; color: #e6edf3; }}
  tr:hover td {{ background: #1f2937; }}
  ul.recs {{ padding-left: 20px; }}
  ul.recs li {{ color: #d29922; margin: 4px 0; font-size: 0.9em; }}
  .meta-grid {{ display: grid; grid-template-columns: 1fr 1fr; gap: 12px; }}
  .meta-item {{ background: #21262d; border-radius: 6px; padding: 12px 16px; }}
  .meta-item label {{ display: block; color: #8b949e; font-size: 0.75em; text-transform: uppercase; }}
  .meta-item span  {{ font-size: 1em; font-weight: bold; color: #39c5cf; }}
  footer {{ color: #8b949e; font-size: 0.78em; text-align: center;
            border-top: 1px solid #30363d; padding-top: 16px; margin-top: 24px; }}
</style>
</head>
<body>
<div class="container">
  <div class="header">
    <h1>🦉 {APP_NAME} <small style="color:#8b949e;font-size:0.5em">{VERSION}</small></h1>
    <p>Password Strength Analysis Report &nbsp;·&nbsp; Generated: {ts}</p>
  </div>

  <div style="text-align:center">
    <div class="badge">{level}</div>
  </div>

  <div class="card">
    <h2>Summary</h2>
    <div class="meta-grid">
      <div class="meta-item"><label>Entropy</label>
        <span>{meta.get('entropy_bits', 0):.1f} bits ({meta.get('entropy_grade', '')})</span></div>
      <div class="meta-item"><label>Charset Pool</label>
        <span>{meta.get('charset_size', 0)} characters</span></div>
      <div class="meta-item"><label>Password Length</label>
        <span>{len(password)} characters</span></div>
      <div class="meta-item"><label>Failed Criteria</label>
        <span>{meta.get('fails', 0)}</span></div>
    </div>
  </div>

  <div class="card">
    <h2>Crack Time Estimates</h2>
    <table>
      <tr><th>Scenario</th><th>Rate</th><th>Estimated Time</th></tr>
      <tr><td>Online Attack (rate-limited login)</td><td>100 /sec</td><td>{meta.get('online_time','N/A')}</td></tr>
      <tr><td>Offline GPU (bcrypt/scrypt)</td><td>10 B /sec</td><td>{meta.get('offline_time','N/A')}</td></tr>
      <tr><td>GPU Cluster (MD5/NTLM)</td><td>10 T /sec</td><td>{meta.get('cluster_time','N/A')}</td></tr>
    </table>
  </div>

  <div class="card">
    <h2>Character Distribution</h2>
    <table>
      <tr><th>Type</th><th>Count</th></tr>
      {dist_rows}
    </table>
  </div>

  <div class="card">
    <h2>Criteria Breakdown</h2>
    <table>
      <tr><th>Criterion</th><th>Status</th><th>Details</th></tr>
      {rows}
    </table>
  </div>

  <div class="card">
    <h2>Recommendations</h2>
    <ul class="recs">{rec_html}</ul>
  </div>

  <footer>
    Report generated by {APP_NAME} {VERSION} &nbsp;·&nbsp; {DEV} &nbsp;·&nbsp; {SITE} &nbsp;·&nbsp; © {YEAR}
  </footer>
</div>
</body>
</html>"""
