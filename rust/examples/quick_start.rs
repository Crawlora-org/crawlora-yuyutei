use crawlora_yuyutei::{Client, ModelYuyuteiGamesResponseDoc, YuyuteiGamesParams};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let api_key = std::env::var("CRAWLORA_API_KEY")?;
    let client = Client::new(api_key)?;
    let response = client.yuyutei.games(Default::default()).await?;
    let data: ModelYuyuteiGamesResponseDoc = response.into_json()?;
    println!("{data:#?}");
    Ok(())
}
