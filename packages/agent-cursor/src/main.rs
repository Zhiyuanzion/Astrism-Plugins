use astrism_adapter_runtime::{decode, find_agent_executable, AgentPluginConfig, Launch, Reply};
use serde_json::{json, Value};

fn executable(config: &AgentPluginConfig) -> Option<String> {
    let path = config.cli_path.trim();
    if !path.is_empty() {
        return Some(path.to_owned());
    }
    find_agent_executable("cursor-agent")
}

#[tokio::main(flavor = "current_thread")]
async fn main() { astrism_runtime::run(handle).await }

async fn handle(method: String, params: Value) -> Reply {
    match method.as_str() {
        "initialize" => Ok(Value::Null),
        "capabilities" => Ok(json!({"transport":"acp","registryId":"cursor"})),
        "agent.executable" => Ok(json!(find_agent_executable("cursor-agent"))),
        "agent.configuredModel" => Ok(json!([null, null])),
        "agent.entry" => Ok(Value::Null),
        "agent.registryMode" => Ok(json!({
            "supported": params["mode"] == "inherit",
            "mode": null
        })),
        "agent.acp" => {
            let config: AgentPluginConfig = decode(&params["config"])?;
            // An installed ACP Registry distribution is resolved by the host.
            // A manually selected Cursor launcher is used unchanged.
            let launch = executable(&config).map(|program| Launch {
                argv: vec![program, "acp".into()],
                mode: None,
            });
            Ok(json!(launch))
        }
        "agent.terminal" => {
            let config: AgentPluginConfig = decode(&params["config"])?;
            executable(&config).map(|program| json!([program]))
                .ok_or_else(|| "Install Cursor through the ACP Registry or configure its CLI path.".into())
        }
        "agent.turn" => Err("Cursor uses the ACP connection. Connect and log in to Cursor before starting a turn.".into()),
        _ => Err(format!("Unknown Cursor adapter method: {method}")),
    }
}
