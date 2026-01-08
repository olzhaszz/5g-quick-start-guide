# 5G Quick Start (Demo)

## Goal
Reach a first “successful registration + basic traffic test” and capture evidence.

## Audience
New joiners / readers who need a structured path to first success.

## Prerequisites
- Basic terms: UE, gNB, 5G Core (AMF/SMF/UPF)
- Access to a lab/simulator OR demo environment
- Baseline configuration file (example: `configs/baseline.yaml`)

## Procedure
1. **Validate environment**
   - Confirm required services are running.
2. **Load baseline configuration**
   - Apply the baseline config and verify parameters.
3. **Start services**
   - Start RAN and core services.
4. **Trigger registration**
   - Run a basic registration/attach flow.
5. **Verify expected output**
   - Registration success indicator
   - Basic traffic test succeeds
6. **Capture evidence**
   - Save logs + screenshots with correct version labels.

## Expected Output
- Successful registration
- Basic traffic flow works
- Evidence captured (timestamped logs + screenshots)

## Diagrams
- `assets/diagrams/5g_architecture.svg`
- `assets/diagrams/flow_registration.svg`
- `assets/diagrams/troubleshooting_map.svg`
