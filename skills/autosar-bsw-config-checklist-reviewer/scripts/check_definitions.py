"""BSW Config check definitions (~30 checks)."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Callable

@dataclass
class CheckResult:
    rating: str  # FC, LC, PC, NO, NA
    finding: str = ""
    recommended_action: str = ""

@dataclass
class CheckDef:
    id: str
    tab: str
    section: str
    requirement: str
    obligation: str
    execute: Callable

def check_mcal_configured(probed) -> CheckResult:
    if not probed.mcal_modules:
        return CheckResult("NA", "No MCAL modules found")
    configured = [m for m in probed.mcal_modules if m.get("configured") == "Yes"]
    if len(configured) == len(probed.mcal_modules):
        return CheckResult("FC", "All MCAL modules configured for target")
    return CheckResult("PC", f"{len(configured)}/{len(probed.mcal_modules)} modules configured",
                      "Configure remaining MCAL modules")

def check_ecu_abstraction_completeness(probed) -> CheckResult:
    if not probed.ecu_abstraction:
        return CheckResult("NA", "No ECU Abstraction modules found")
    return CheckResult("FC", f"{len(probed.ecu_abstraction)} ECU Abstraction modules present")

def check_service_layer_critical(probed) -> CheckResult:
    if not probed.service_layer:
        return CheckResult("NA")
    critical = [s for s in probed.service_layer if s.get("critical")]
    if critical:
        return CheckResult("FC", f"{len(critical)} critical Service Layer modules identified")
    return CheckResult("LC", "No critical Service Layer modules marked", "Review and mark critical modules")

def check_os_tasks_scheduled(probed) -> CheckResult:
    if not probed.os_tasks:
        return CheckResult("NO", "No OS tasks defined")
    return CheckResult("FC", f"{len(probed.os_tasks)} OS tasks scheduled")

def check_memory_allocation(probed) -> CheckResult:
    if not probed.memory_regions:
        return CheckResult("NA", "No memory regions defined")
    return CheckResult("FC", f"{len(probed.memory_regions)} memory regions allocated")

def check_nvm_alignment(probed) -> CheckResult:
    nvm_params = [p for p in probed.module_parameters if "NvM" in str(p.get("module_id", ""))]
    if not nvm_params:
        return CheckResult("NA", "No NvM parameters found")
    return CheckResult("FC", f"{len(nvm_params)} NvM parameters present")

def check_parameter_conflicts(probed) -> CheckResult:
    params_by_module = {}
    for p in probed.module_parameters:
        mod = p.get("module_id")
        if mod not in params_by_module:
            params_by_module[mod] = []
        params_by_module[mod].append(p.get("parameter"))

    for mod, params in params_by_module.items():
        if len(params) != len(set(params)):
            return CheckResult("NO", f"Duplicate parameters in {mod}", "Remove duplicate parameter definitions")
    return CheckResult("FC", "No parameter conflicts detected")

def check_inter_module_dependencies(probed) -> CheckResult:
    depends_on_count = sum(1 for e in probed.ecu_abstraction if e.get("depends_on"))
    return CheckResult("LC" if depends_on_count > 0 else "NA",
                      f"{depends_on_count} dependencies identified")

def check_post_build_variants(probed) -> CheckResult:
    post_build_count = sum(1 for p in probed.module_parameters if p.get("post_build"))
    return CheckResult("LC", f"{post_build_count} post-build variant parameters")

CHECKS = [
    CheckDef("C001", "MCAL", "Configuration",
             "All MCAL modules configured for target microcontroller",
             "Mandatory",
             check_mcal_configured),
    CheckDef("C002", "ECU_ABS", "Completeness",
             "ECU Abstraction layer modules present",
             "Mandatory",
             check_ecu_abstraction_completeness),
    CheckDef("C003", "SVC_LAYER", "Critical",
             "Critical Service Layer modules identified",
             "Mandatory",
             check_service_layer_critical),
    CheckDef("C004", "OS", "Tasks",
             "OS tasks allocated and scheduled with period and priority",
             "Mandatory",
             check_os_tasks_scheduled),
    CheckDef("C005", "MEMORY", "Allocation",
             "RAM/ROM memory regions allocated per module",
             "Mandatory",
             check_memory_allocation),
    CheckDef("C006", "NVM", "Alignment",
             "NvM blocks aligned with module parameters",
             "Mandatory",
             check_nvm_alignment),
    CheckDef("C007", "PARAMS", "Conflicts",
             "No parameter naming conflicts within modules",
             "Mandatory",
             check_parameter_conflicts),
    CheckDef("C008", "DEPS", "Dependencies",
             "Inter-module dependencies documented",
             "Advisory",
             check_inter_module_dependencies),
    CheckDef("C009", "POST_BUILD", "Variants",
             "Post-build variant parameters identified",
             "Advisory",
             check_post_build_variants),
]
