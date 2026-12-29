require_relative "lib/crawlora/yuyutei/version"

Gem::Specification.new do |spec|
  spec.name = "crawlora-yuyutei"
  spec.version = Crawlora::Yuyutei::VERSION
  spec.summary = "Yuyu-tei API client for Crawlora (10 endpoints)"
  spec.description = "Ruby client for Crawlora's hosted Yuyu-tei API. Access trading card games, sets, singles, buy and sell prices, and sealed products. Requires a Crawlora API key."
  spec.authors = ["Crawlora"]
  spec.license = "MIT"
  spec.required_ruby_version = ">= 2.6"
  spec.files = Dir["lib/**/*.rb", "README.md", "CHANGELOG.md", "LICENSE"]
  spec.require_paths = ["lib"]
  spec.homepage = "https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=yuyutei-ruby-homepage"
  spec.metadata = { "source_code_uri" => "https://github.com/Crawlora-org/crawlora-yuyutei", "documentation_uri" => "https://github.com/Crawlora-org/crawlora-yuyutei/blob/main/ruby/README.md", "rubygems_mfa_required" => "true" }

end
