"""Offline structural/invariant checks. Does not validate Kilo runtime or upstream schema."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EXPECTED = {
    "personal-open-source": {"openai", "openrouter"},
    "consultancy-openai-only": {"openai"},
    "consultancy-openrouter-approved": {"openai", "openrouter"},
    "restricted-client-azure": {"azure"},
}
SCHEMA = "https://app.kilo.ai/config.json"

# Explicit catalogue contract (role, tier, reasoning variant).
CATALOGUE = {
    "delivery-lead": ("delivery-lead", "advanced", "high"),
    "delivery-lead-expert": ("delivery-lead", "expert", "high"),
    "plan": ("plan", "advanced", "medium"),
    "plan-expert": ("plan", "expert", "high"),
    "code": ("code", "efficient", None),
    "code-advanced": ("code", "advanced", "medium"),
    "code-expert": ("code", "expert", "high"),
    "debug": ("debug", "advanced", "high"),
    "debug-expert": ("debug", "expert", "high"),
    "review": ("review", "advanced", "medium"),
    "review-expert": ("review", "expert", "high"),
    "security-review": ("security-review", "advanced", "high"),
    "security-review-expert": ("security-review", "expert", "high"),
    "test": ("test", "efficient", None),
    "test-advanced": ("test", "advanced", "medium"),
    "docs": ("docs", "efficient", None),
    "ask": ("ask", "efficient", None),
    "ask-advanced": ("ask", "advanced", "medium"),
}
ROLE_NAMES = {role for role, _, _ in CATALOGUE.values()}
READ_ONLY = {"delivery-lead", "plan", "review", "security-review", "ask"}
REVIEW_ROLES = {"review", "security-review"}
GIT = "git --no-pager --no-optional-locks"
DIFF = GIT + " diff --no-ext-diff --no-textconv"
REVIEW_BASH = {"*": "deny", GIT + " status --short --branch": "ask", DIFF: "ask", DIFF + " *": "ask"}
SOL = "openai/gpt-6.2-sol"
ASTRA = "openai/gpt-6.3-astra"
FLASH = "openrouter/deepseek/deepseek-v4.1-flash"
AZURE = "azure/gpt-5.5"

def assert_catalogue(cfg, folder, name):
    restricted = name == "restricted-client-azure"
    openai_only = name == "consultancy-openai-only"
    assert set(k for k, v in cfg["agent"].items() if v.get("mode") == "primary") == set(CATALOGUE)
    prompt_dir = folder / ".kilo/prompts"
    assert {p.stem for p in prompt_dir.glob("*.md")} == ROLE_NAMES
    roles = {}
    for agent_id, (role, tier, variant) in CATALOGUE.items():
        a = cfg["agent"][agent_id]
        expected_model = AZURE if restricted else {"efficient": SOL if openai_only else FLASH, "advanced": SOL, "expert": ASTRA}[tier]
        expected_variant = None if restricted else "low" if openai_only and tier == "efficient" else variant
        assert a["model"] == expected_model and a.get("variant") == expected_variant, agent_id
        assert a["prompt"] == "{file:./prompts/" + role + ".md}", agent_id
        prompt_path = folder / ".kilo" / a["prompt"][6:-1]
        assert prompt_path.resolve().parent == prompt_dir.resolve()
        assert prompt_path.is_file() and prompt_path.read_text().strip()
        assert a["permission"] == roles.setdefault(role, a["permission"]), agent_id
        if role in READ_ONLY:
            assert a["permission"]["edit"] == a["permission"]["task"] == "deny"
            assert a["permission"]["bash"] == (REVIEW_BASH if role in REVIEW_ROLES and not restricted else "deny")
            if role in REVIEW_ROLES and not restricted:
                assert list(a["permission"]["bash"]) == list(REVIEW_BASH)
        if restricted:
            assert all(a["permission"][tool] == "deny" for tool in ("task", "webfetch", "websearch"))
        if role in ("code", "debug") and not restricted:
            assert a["permission"]["task"] == "ask"
    for role in ROLE_NAMES:
        reference = ROOT / "templates/personal-open-source/.kilo/prompts" / (role + ".md")
        assert (prompt_dir / (role + ".md")).read_bytes() == reference.read_bytes()

def load(path):
    data = json.loads(path.read_text(encoding="utf-8"))
    assert data["$schema"] == SCHEMA, path
    return data

def ids(config):
    for key in ("model", "small_model", "memory_model", "subagent_model"):
        if key in config:
            yield config[key]
    for agent in config["agent"].values():
        if "model" in agent:
            yield agent["model"]

def assert_baseline(cfg):
    assert "kilo" in cfg["disabled_providers"]
    assert cfg["share"] == "disabled"
    assert cfg["default_agent"] == "code"
    assert cfg["permission"]["read"][".env"] == "deny"
    assert cfg["permission"]["external_directory"] == "deny"
    assert cfg["permission"]["bash"] == "ask"
    assert cfg["agent"]["review"]["permission"]["edit"] == "deny"

def assert_routing(cfg):
    providers = cfg["models"]["openrouter/deepseek/deepseek-v4.1-flash"]["options"]["provider"]
    assert providers["zdr"] is True and providers["data_collection"] == "deny"
    assert providers["only"] == ["deepinfra", "fireworks", "baseten"]

global_cfg = load(ROOT / "global" / "kilo.jsonc")
assert_baseline(global_cfg)
assert_routing(global_cfg)
assert global_cfg["agent"]["review"]["permission"]["bash"] == REVIEW_BASH
assert global_cfg["experimental"]["openTelemetry"] is False
for name, allowed in EXPECTED.items():
    folder = ROOT / "templates" / name
    cfg = load(folder / ".kilo/kilo.jsonc")
    assert_baseline(cfg)
    assert set(cfg["enabled_providers"]) == allowed, name
    assert not (set(cfg["disabled_providers"]) & allowed), name
    assert all(model.split("/", 1)[0] in allowed for model in ids(cfg)), name
    assert (folder / ".kilocodeignore").is_file()
    assert "{env:" not in json.dumps(cfg)  # repository options cannot resolve these
    if "openrouter" in allowed:
        assert_routing(cfg)
    if name == "restricted-client-azure":
        assert set(ids(cfg)) == {"azure/gpt-5.5"}
        assert cfg["permission"]["webfetch"] == cfg["permission"]["websearch"] == "deny"
        assert cfg["permission"]["task"] == "deny"
        assert cfg["snapshot"] is False
    assert cfg["shared_agent_board"] is False
    expected_task = "deny" if name == "restricted-client-azure" else "ask"
    assert cfg["permission"]["task"] == expected_task
    for role in ("delivery-lead", "test", "security-review", "docs"):
        agent = cfg["agent"][role]
        assert agent["mode"] == "primary" and agent["permission"]["task"] == "deny"
        if role in ("delivery-lead", "security-review"):
            assert agent["permission"]["edit"] == "deny"
            assert agent["permission"]["bash"] == (REVIEW_BASH if role == "security-review" and name != "restricted-client-azure" else "deny")
    assert not (folder / ".kilo/agent-manager.json").exists()
    assert not (folder / ".kilo/setup-script.ps1").exists()
    assert "/.kilo/worktrees/" in (folder / ".kilocodeignore").read_text()
    assert_catalogue(cfg, folder, name)
    print(f"PASS: {name} — 18 agents, nine shared prompts, model-tier and privacy checks")
azure = load(ROOT / "global/azure-provider.example.jsonc")
assert azure["provider"]["azure"]["options"]["apiKey"] == "{env:KILO_CLIENT_AZURE_API_KEY}"
assert azure["provider"]["azure"]["models"]["gpt-5.5"]["id"] == "REPLACE_WITH_APPROVED_DEPLOYMENT_NAME"
print("PASS: global baseline and Azure placeholder")
assert (ROOT / "agent-manager/windows/setup-script.ps1").is_file()
assert (ROOT / "agent-manager/windows/node/run-script.ps1").is_file()
assert (ROOT / "agent-manager/windows/dotnet/run-script.ps1").is_file()
assert "/.kilo/agent-manager.json" in (ROOT / "agent-manager/gitignore.agent-manager").read_text()
hook = (ROOT / "agent-manager/windows/setup-script.ps1").read_text()
assert ".kilo/prompts/$name.md" in hook
assert all("'" + role + "'" in hook for role in ROLE_NAMES)
print("PASS: Agent Manager additions")
print("All offline structural checks passed. Live Kilo acceptance checks remain required.")
