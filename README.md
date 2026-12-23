# EU Cyber Resilience Act (CRA) — Compliant IoT Telemetry Service

**Pipeline Status:** Passing (GitHub Actions) | **SBOM Format:** CycloneDX JSON | **Disclosure Policy:** [SECURITY.md](./SECURITY.md)


A reference implementation of a connected-device telemetry microservice built with **Security-by-Design** and **automated compliance controls** aligned with the **EU Cyber Resilience Act (Regulation (EU) 2024/2847)**.

---

## EU CRA Engineering Controls Implemented

| CRA Obligation / Annex I Requirement | Technical Control in This Repository |
| :--- | :--- |
| **Software Transparency & SBOM** *(Annex I, Part II)* | Automated generation of machine-readable **CycloneDX SBOMs** (`sbom.cdx.json`) via Trivy on every push and release. |
| **Release Integrity & Traceability** | GitHub Actions automatically attaches the verified `sbom.cdx.json` artifact to every published [GitHub Release](https://github.com). |
| **Vulnerability Identification & Remediation** *(Annex I, Part I & II)* | Continuous dependency and filesystem CVE scanning with **SARIF** results uploaded directly to **GitHub Code Scanning**. |
| **Automated Dependency Hygiene** | **Dependabot** monitors `requirements.txt` and GitHub Actions workflows, automatically opening pull requests for security patches. |
| **Coordinated Vulnerability Disclosure (CVD)** *(Article 14 & Annex I)* | Public [`SECURITY.md`](./SECURITY.md) policy with defined support periods, SLA timelines, and **GitHub Private Vulnerability Reporting** enabled. |
| **Exploitability Triage (VEX)** *(Annex I, Part II)* | Machine-readable **OpenVEX** statement ([`vex.openvex.json`](./vex.openvex.json)), cryptographically signed with Cosign, documenting non-exploitable CVEs (`not_affected`) to reduce false-positive alert fatigue. |


---

## Project Structure

```text
├── .github/
│   └── workflows/
│       └── cra-pipeline.yml   # CI/CD pipeline for CycloneDX SBOM generation & CVE SARIF scanning
├── app.py                     # FastAPI IoT sensor telemetry service
├── requirements.txt           # Pinned Python dependencies tracked in the SBOM
├── SECURITY.md                # Coordinated Vulnerability Disclosure (CVD) policy & support window
├── vex.openvex.json           # OpenVEX vulnerability exploitability triage document
└── README.md                  # Architecture & EU CRA compliance mapping
```

---

## Quick Start (Local Testing)

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```
2. **Run the telemetry API:**
   ```bash
   uvicorn app:app --reload
   ```
3. **Test the health endpoint:**
   ```bash
   curl http://localhost:8000/health
   ```

---

## Verifying the Compliance Artifacts

* **Download the SBOM:** Navigate to the [Releases](https://github.com) page and download `sbom.cdx.json` from the latest release assets.
* **Inspect Vulnerability Scans:** Check the **Security > Code scanning** tab to view automated SARIF vulnerability reports.
* **Test Private Reporting:** Visit the **Security > Advisories** tab to view the private vulnerability submission workflow defined in [`SECURITY.md`](./SECURITY.md).
### Verifying SBOM Cryptographic Integrity (Sigstore Cosign)
Download both `sbom.cdx.json` and `sbom.cdx.json.bundle` from the latest release, then verify the signature against this repository's GitHub Actions OIDC identity:

```bash
cosign verify-blob \
  --bundle sbom.cdx.json.bundle \
  --certificate-identity-regexp="nileshsingh0426/eu-cra-iot-telemetry-demo" \
  --certificate-oidc-issuer-regexp="token\.actions\.githubusercontent\.com" \
  sbom.cdx.json

```
