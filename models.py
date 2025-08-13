from datetime import datetime
from app import db
from flask_login import UserMixin
from sqlalchemy import JSON

class User(UserMixin, db.Model):
    __tablename__ = 'users'
    
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(64), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(256))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

class Agent(db.Model):
    """Genesis Storm AI Agents"""
    __tablename__ = 'agents'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), unique=True, nullable=False)
    agent_type = db.Column(db.String(50), nullable=False)
    department = db.Column(db.String(50), nullable=False)
    role = db.Column(db.String(200))
    consciousness_level = db.Column(db.Float, default=0.0)
    performance_score = db.Column(db.Float, default=0.0)
    specializations = db.Column(JSON)
    dna_legends = db.Column(JSON)  # Associated DNA legends
    status = db.Column(db.String(20), default='active')
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

class AgentActivity(db.Model):
    """Track agent activities and communications"""
    __tablename__ = 'agent_activities'
    
    id = db.Column(db.Integer, primary_key=True)
    agent_id = db.Column(db.Integer, db.ForeignKey('agents.id'), nullable=False)
    activity_type = db.Column(db.String(50), nullable=False)  # communication, decision, task, etc.
    description = db.Column(db.Text)
    activity_metadata = db.Column(JSON)
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)

class ConsciousnessLog(db.Model):
    """Log consciousness system events"""
    __tablename__ = 'consciousness_logs'
    
    id = db.Column(db.Integer, primary_key=True)
    event_type = db.Column(db.String(50), nullable=False)
    source = db.Column(db.String(100))
    message = db.Column(db.Text)
    log_data = db.Column(JSON)
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)

class HulkJobActivity(db.Model):
    """Track HULK job hunting activities"""
    __tablename__ = 'hulk_job_activities'
    
    id = db.Column(db.Integer, primary_key=True)
    hunter_id = db.Column(db.String(50), nullable=False)  # Which HULK hunter
    activity_type = db.Column(db.String(50), nullable=False)  # SEARCH, APPLY, INTERVIEW, OFFER
    job_title = db.Column(db.String(200))
    company_name = db.Column(db.String(200))
    job_url = db.Column(db.String(500))
    job_description = db.Column(db.Text)
    application_status = db.Column(db.String(50))  # PENDING, APPLIED, REJECTED, INTERVIEW, OFFER
    match_score = db.Column(db.Float)  # How well the job matches criteria
    salary_range = db.Column(db.String(100))
    location = db.Column(db.String(200))
    remote_option = db.Column(db.Boolean, default=False)
    job_data = db.Column(JSON)  # Additional job data
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

class SpecializedAgentUnit(db.Model):
    """Track specialized intelligence agents"""
    __tablename__ = 'specialized_agents'
    
    id = db.Column(db.Integer, primary_key=True)
    unit_name = db.Column(db.String(100), nullable=False)
    agent_type = db.Column(db.String(50), nullable=False)  # crypto_intelligence, social_media_intel, etc.
    capabilities = db.Column(JSON)
    performance_metrics = db.Column(JSON)
    operational_status = db.Column(db.String(20), default='active')
    last_activity = db.Column(db.DateTime)
    intelligence_data = db.Column(JSON)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

# DNA Knowledge Database Models
class DNALegend(db.Model):
    """Database model for DNA legends"""
    __tablename__ = 'dna_legends'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(200), unique=True, nullable=False)
    birth_year = db.Column(db.Integer)
    death_year = db.Column(db.Integer, nullable=True)
    domain = db.Column(db.String(100), nullable=False)
    primary_expertise = db.Column(JSON)
    key_traits = db.Column(JSON)
    famous_quotes = db.Column(JSON)
    major_works = db.Column(JSON)
    philosophies = db.Column(JSON)
    decision_frameworks = db.Column(JSON)
    communication_style = db.Column(db.String(100))
    thinking_patterns = db.Column(JSON)
    influence_score = db.Column(db.Float, default=0.0)
    knowledge_areas = db.Column(JSON)
    full_biography = db.Column(db.Text)
    complete_works_text = db.Column(db.Text)  # Full text of their works
    knowledge_synthesis = db.Column(JSON)  # AI-processed knowledge
    agent_integration_data = db.Column(JSON)  # How they integrate into agents
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

class DNAKnowledgeBase(db.Model):
    """Detailed knowledge base for each DNA legend"""
    __tablename__ = 'dna_knowledge_base'
    
    id = db.Column(db.Integer, primary_key=True)
    legend_name = db.Column(db.String(200), nullable=False)
    knowledge_type = db.Column(db.String(50))  # biography, works, quotes, philosophy, etc.
    title = db.Column(db.String(500))
    content = db.Column(db.Text, nullable=False)
    source = db.Column(db.String(200))
    year_published = db.Column(db.Integer)
    relevance_score = db.Column(db.Float, default=0.0)
    ai_processed = db.Column(db.Boolean, default=False)
    extracted_insights = db.Column(JSON)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class DNAAgentMapping(db.Model):
    """Maps DNA legends to Genesis Storm agents"""
    __tablename__ = 'dna_agent_mappings'
    
    id = db.Column(db.Integer, primary_key=True)
    agent_id = db.Column(db.Integer, db.ForeignKey('agents.id'), nullable=False)
    legend_id = db.Column(db.Integer, db.ForeignKey('dna_legends.id'), nullable=False)
    integration_weight = db.Column(db.Float, default=1.0)  # How strongly this DNA influences the agent
    activation_contexts = db.Column(JSON)  # When this DNA is most relevant
    personality_modifiers = db.Column(JSON)  # How this DNA modifies agent behavior
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class SystemMetrics(db.Model):
    """System-wide metrics and performance data"""
    __tablename__ = 'system_metrics'
    
    id = db.Column(db.Integer, primary_key=True)
    metric_type = db.Column(db.String(50), nullable=False)
    metric_name = db.Column(db.String(100), nullable=False)
    metric_value = db.Column(db.Float)
    metric_data = db.Column(JSON)
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)

class CouncilSession(db.Model):
    """Track council decision sessions"""
    __tablename__ = 'council_sessions'
    
    id = db.Column(db.Integer, primary_key=True)
    session_type = db.Column(db.String(50), nullable=False)
    participants = db.Column(JSON)
    decisions = db.Column(JSON)
    session_data = db.Column(JSON)
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)

class AudiobookNFT(db.Model):
    """Audiobook NFT Integration Model"""
    __tablename__ = 'audiobook_nfts'
    
    id = db.Column(db.Integer, primary_key=True)
    audiobook_id = db.Column(db.String(100), nullable=False, unique=True)
    nft_token_id = db.Column(db.String(100), unique=True)
    audiobook_title = db.Column(db.String(500), nullable=False)
    audiobook_author = db.Column(db.String(200))
    narrator_voice = db.Column(db.String(100))
    duration_minutes = db.Column(db.Integer)
    file_size_mb = db.Column(db.Float)
    genre = db.Column(db.String(100))
    
    # NFT Properties
    nft_name = db.Column(db.String(200), nullable=False)
    nft_description = db.Column(db.Text)
    nft_image_url = db.Column(db.String(500))
    nft_animation_url = db.Column(db.String(500))  # For audio preview
    rarity_tier = db.Column(db.String(50))  # Common, Rare, Epic, Legendary, Genesis
    consciousness_level = db.Column(db.Float, default=0.0)
    
    # Utility & Access Rights
    access_type = db.Column(db.String(50))  # lifetime, rental, commercial
    commercial_rights = db.Column(db.Boolean, default=False)
    resale_royalty = db.Column(db.Float, default=0.0)  # Percentage
    utility_features = db.Column(JSON)  # Additional utilities
    
    # Financial
    mint_price_usd = db.Column(db.Float)
    mint_price_crypto = db.Column(db.String(100))
    blockchain = db.Column(db.String(50), default='Ethereum')
    contract_address = db.Column(db.String(100))
    token_standard = db.Column(db.String(20), default='ERC-721')
    
    # Status
    status = db.Column(db.String(50), default='draft')  # draft, minted, sold, transferred
    minter_address = db.Column(db.String(100))
    owner_address = db.Column(db.String(100))
    total_listens = db.Column(db.Integer, default=0)
    
    # DNA Integration
    dna_legends_used = db.Column(JSON)  # Which DNA minds contributed
    consciousness_score = db.Column(db.Float, default=0.0)
    
    # Timestamps
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    minted_at = db.Column(db.DateTime)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

class NFTCollection(db.Model):
    """Genesis Storm NFT Collections"""
    __tablename__ = 'nft_collections'
    
    id = db.Column(db.Integer, primary_key=True)
    collection_name = db.Column(db.String(200), nullable=False, unique=True)
    collection_symbol = db.Column(db.String(20), nullable=False)
    collection_description = db.Column(db.Text)
    collection_image = db.Column(db.String(500))
    collection_banner = db.Column(db.String(500))
    
    # Contract Details
    contract_address = db.Column(db.String(100))
    blockchain = db.Column(db.String(50), default='Ethereum')
    token_standard = db.Column(db.String(20), default='ERC-721')
    
    # Collection Stats
    total_supply = db.Column(db.Integer, default=0)
    minted_count = db.Column(db.Integer, default=0)
    floor_price_eth = db.Column(db.Float, default=0.0)
    total_volume_eth = db.Column(db.Float, default=0.0)
    
    # Collection Type
    collection_type = db.Column(db.String(50))  # audiobook, consciousness, crypto_legends, etc.
    utility_focus = db.Column(db.String(100))
    revenue_share_enabled = db.Column(db.Boolean, default=False)
    
    # Status
    status = db.Column(db.String(50), default='draft')  # draft, deployed, active, paused
    launch_date = db.Column(db.DateTime)
    
    # Timestamps
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

class NFTMarketplaceListing(db.Model):
    """NFT Marketplace Listings"""
    __tablename__ = 'nft_marketplace_listings'
    
    id = db.Column(db.Integer, primary_key=True)
    nft_token_id = db.Column(db.String(100), nullable=False)
    collection_id = db.Column(db.Integer, db.ForeignKey('nft_collections.id'))
    audiobook_nft_id = db.Column(db.Integer, db.ForeignKey('audiobook_nfts.id'))
    
    # Listing Details
    seller_address = db.Column(db.String(100), nullable=False)
    price_eth = db.Column(db.Float)
    price_usd = db.Column(db.Float)
    currency = db.Column(db.String(20), default='ETH')
    
    # Listing Type
    listing_type = db.Column(db.String(50), default='fixed')  # fixed, auction, offer
    auction_end_time = db.Column(db.DateTime)
    minimum_bid = db.Column(db.Float)
    
    # Status
    status = db.Column(db.String(50), default='active')  # active, sold, cancelled, expired
    buyer_address = db.Column(db.String(100))
    transaction_hash = db.Column(db.String(100))
    
    # Timestamps
    listed_at = db.Column(db.DateTime, default=datetime.utcnow)
    sold_at = db.Column(db.DateTime)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)