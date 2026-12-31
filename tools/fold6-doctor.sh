#!/usr/bin/env bash
# Read-only diagnostics for Termux or a Linux shell. No root required.
set -u

metric() {
  local label="$1" path="$2" value
  if [[ -r "$path" ]] && { IFS= read -r value < "$path"; } 2>/dev/null; then
    printf '%s: %s\n' "$label" "$value"
  else
    printf '%s: no disponible\n' "$label"
  fi
}

printf 'Fold diagnostics | %s\n' "$(date '+%Y-%m-%d %H:%M:%S')"
printf 'UID: %s\n' "$(id -u)"
if [[ -x /system/bin/getprop ]]; then
  printf 'Modelo: %s\n' "$(/system/bin/getprop ro.product.model)"
fi
for cpu in /sys/devices/system/cpu/cpu[0-9]*/cpufreq; do
  [[ -d "$cpu" ]] || continue
  metric "${cpu%/cpufreq} actual kHz" "$cpu/scaling_cur_freq"
  metric "${cpu%/cpufreq} max kHz" "$cpu/scaling_max_freq"
done
gpu=/sys/class/devfreq/3d00000.qcom,kgsl-3d0
metric 'GPU actual Hz' "$gpu/cur_freq"
metric 'GPU max Hz' "$gpu/max_freq"
metric 'Bateria %' /sys/class/power_supply/battery/capacity
metric 'Bateria decimas C' /sys/class/power_supply/battery/temp
metric 'Bateria estado' /sys/class/power_supply/battery/status
if [[ -r /proc/meminfo ]] && command -v grep >/dev/null; then
  grep -E '^(MemTotal|MemAvailable|SwapTotal|SwapFree):' /proc/meminfo || true
fi
printf 'Las lecturas dependen de permisos y son instantaneas. No modifica ajustes.\n'
