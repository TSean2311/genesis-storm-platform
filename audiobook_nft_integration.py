#!/usr/bin/env python3
"""
Genesis Audiobook NFT Integration System
Connects Genesis Audiobook Studio with Genesis Storm NFT Marketplace
"""

import os
import json
import logging
from datetime import datetime
from typing import Dict, List, Optional, Tuple
from flask import current_app
from models import AudiobookNFT, NFTCollection, NFTMarketplaceListing, db

class AudiobookNFTIntegrator:
    """Integrates audiobooks with NFT functionality"""
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self.rarity_tiers = {
            'Common': {'consciousness_min': 0, 'royalty': 0.02, 'utility_level': 1},
            'Rare': {'consciousness_min': 25, 'royalty': 0.05, 'utility_level': 2},
            'Epic': {'consciousness_min': 50, 'royalty': 0.10, 'utility_level': 3},
            'Legendary': {'consciousness_min': 75, 'royalty': 0.15, 'utility_level': 4},
            'Genesis': {'consciousness_min': 90, 'royalty': 0.25, 'utility_level': 5}
        }
    
    def create_audiobook_nft(self, audiobook_data: Dict) -> Optional[AudiobookNFT]:
        """Create an NFT for a newly generated audiobook"""
        try:
            # Calculate consciousness level and rarity
            consciousness_level = self._calculate_consciousness_level(audiobook_data)
            rarity_tier = self._determine_rarity_tier(consciousness_level)
            
            # Generate NFT metadata
            nft_metadata = self._generate_nft_metadata(audiobook_data, rarity_tier)
            
            # Create AudiobookNFT record
            audiobook_nft = AudiobookNFT(
                audiobook_id=audiobook_data.get('id', f"ab_{datetime.now().strftime('%Y%m%d_%H%M%S')}"),
                audiobook_title=audiobook_data.get('title', 'Untitled Audiobook'),
                audiobook_author=audiobook_data.get('author', 'AI Generated'),
                narrator_voice=audiobook_data.get('voice_type', 'Genesis AI Narrator'),
                duration_minutes=audiobook_data.get('duration_minutes', 0),
                file_size_mb=audiobook_data.get('file_size_mb', 0),
                genre=audiobook_data.get('genre', 'AI Literature'),
                
                # NFT Properties
                nft_name=nft_metadata['name'],
                nft_description=nft_metadata['description'],
                nft_image_url=nft_metadata['image_url'],
                nft_animation_url=nft_metadata.get('animation_url'),
                rarity_tier=rarity_tier,
                consciousness_level=consciousness_level,
                
                # Utility & Rights
                access_type='lifetime',
                commercial_rights=rarity_tier in ['Legendary', 'Genesis'],
                resale_royalty=self.rarity_tiers[rarity_tier]['royalty'],
                utility_features=self._get_utility_features(rarity_tier),
                
                # Financial
                mint_price_usd=self._calculate_mint_price(rarity_tier),
                blockchain='Ethereum',
                token_standard='ERC-721',
                
                # DNA Integration
                dna_legends_used=audiobook_data.get('dna_legends', []),
                consciousness_score=consciousness_level,
                
                status='draft'
            )
            
            db.session.add(audiobook_nft)
            db.session.commit()
            
            self.logger.info(f"🎧🎨 Created NFT for audiobook: {audiobook_nft.audiobook_title} (Rarity: {rarity_tier})")
            return audiobook_nft
            
        except Exception as e:
            self.logger.error(f"❌ Failed to create audiobook NFT: {str(e)}")
            db.session.rollback()
            return None
    
    def mint_audiobook_nft(self, audiobook_nft_id: int, minter_address: str) -> bool:
        """Mint the audiobook NFT on blockchain"""
        try:
            audiobook_nft = AudiobookNFT.query.get(audiobook_nft_id)
            if not audiobook_nft:
                return False
            
            # Generate unique token ID
            token_id = f"GAB_{audiobook_nft.id}_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
            
            # Update NFT with minting info
            audiobook_nft.nft_token_id = token_id
            audiobook_nft.minter_address = minter_address
            audiobook_nft.owner_address = minter_address
            audiobook_nft.status = 'minted'
            audiobook_nft.minted_at = datetime.utcnow()
            
            # Create marketplace listing (auto-list)
            self._create_marketplace_listing(audiobook_nft)
            
            db.session.commit()
            
            self.logger.info(f"⛏️ Minted audiobook NFT: {token_id}")
            return True
            
        except Exception as e:
            self.logger.error(f"❌ Failed to mint audiobook NFT: {str(e)}")
            db.session.rollback()
            return False
    
    def get_audiobook_collections(self) -> List[Dict]:
        """Get all audiobook NFT collections"""
        try:
            collections = NFTCollection.query.filter_by(collection_type='audiobook').all()
            
            collection_data = []
            for collection in collections:
                # Get collection statistics
                nfts_in_collection = AudiobookNFT.query.filter_by(status='minted').count()
                
                collection_info = {
                    'id': collection.id,
                    'name': collection.collection_name,
                    'symbol': collection.collection_symbol,
                    'description': collection.collection_description,
                    'total_supply': collection.total_supply,
                    'minted_count': nfts_in_collection,
                    'floor_price_eth': collection.floor_price_eth,
                    'collection_image': collection.collection_image,
                    'status': collection.status,
                    'launch_date': collection.launch_date.isoformat() if collection.launch_date else None
                }
                collection_data.append(collection_info)
            
            return collection_data
            
        except Exception as e:
            self.logger.error(f"❌ Failed to get audiobook collections: {str(e)}")
            return []
    
    def get_user_audiobook_nfts(self, user_address: str) -> List[Dict]:
        """Get all audiobook NFTs owned by a user"""
        try:
            user_nfts = AudiobookNFT.query.filter_by(owner_address=user_address).all()
            
            nft_data = []
            for nft in user_nfts:
                nft_info = {
                    'id': nft.id,
                    'token_id': nft.nft_token_id,
                    'audiobook_title': nft.audiobook_title,
                    'audiobook_author': nft.audiobook_author,
                    'narrator_voice': nft.narrator_voice,
                    'duration_minutes': nft.duration_minutes,
                    'rarity_tier': nft.rarity_tier,
                    'consciousness_level': nft.consciousness_level,
                    'commercial_rights': nft.commercial_rights,
                    'total_listens': nft.total_listens,
                    'nft_image_url': nft.nft_image_url,
                    'utility_features': nft.utility_features,
                    'minted_at': nft.minted_at.isoformat() if nft.minted_at else None
                }
                nft_data.append(nft_info)
            
            return nft_data
            
        except Exception as e:
            self.logger.error(f"❌ Failed to get user audiobook NFTs: {str(e)}")
            return []
    
    def get_marketplace_listings(self, limit: int = 50) -> List[Dict]:
        """Get active marketplace listings for audiobook NFTs"""
        try:
            listings = (NFTMarketplaceListing.query
                       .join(AudiobookNFT, NFTMarketplaceListing.audiobook_nft_id == AudiobookNFT.id)
                       .filter(NFTMarketplaceListing.status == 'active')
                       .limit(limit)
                       .all())
            
            listing_data = []
            for listing in listings:
                audiobook_nft = AudiobookNFT.query.get(listing.audiobook_nft_id)
                
                listing_info = {
                    'listing_id': listing.id,
                    'token_id': listing.nft_token_id,
                    'audiobook_title': audiobook_nft.audiobook_title,
                    'audiobook_author': audiobook_nft.audiobook_author,
                    'rarity_tier': audiobook_nft.rarity_tier,
                    'consciousness_level': audiobook_nft.consciousness_level,
                    'price_eth': listing.price_eth,
                    'price_usd': listing.price_usd,
                    'seller_address': listing.seller_address,
                    'nft_image_url': audiobook_nft.nft_image_url,
                    'commercial_rights': audiobook_nft.commercial_rights,
                    'listed_at': listing.listed_at.isoformat(),
                    'utility_features': audiobook_nft.utility_features
                }
                listing_data.append(listing_info)
            
            return listing_data
            
        except Exception as e:
            self.logger.error(f"❌ Failed to get marketplace listings: {str(e)}")
            return []
    
    def _calculate_consciousness_level(self, audiobook_data: Dict) -> float:
        """Calculate consciousness level based on audiobook quality and DNA integration"""
        base_score = 0.0
        
        # Factor in DNA legends used
        dna_legends = audiobook_data.get('dna_legends', [])
        base_score += min(len(dna_legends) * 5, 40)  # Max 40 points for DNA diversity
        
        # Factor in content quality metrics
        content_quality = audiobook_data.get('content_quality_score', 50)
        base_score += content_quality * 0.4  # Max 40 points for content quality
        
        # Factor in voice quality and narration
        voice_quality = audiobook_data.get('voice_quality_score', 50)
        base_score += voice_quality * 0.2  # Max 20 points for voice quality
        
        return min(base_score, 100.0)
    
    def _determine_rarity_tier(self, consciousness_level: float) -> str:
        """Determine NFT rarity tier based on consciousness level"""
        for tier in reversed(list(self.rarity_tiers.keys())):
            if consciousness_level >= self.rarity_tiers[tier]['consciousness_min']:
                return tier
        return 'Common'
    
    def _generate_nft_metadata(self, audiobook_data: Dict, rarity_tier: str) -> Dict:
        """Generate NFT metadata for audiobook"""
        title = audiobook_data.get('title', 'Untitled Audiobook')
        author = audiobook_data.get('author', 'AI Generated')
        
        metadata = {
            'name': f"{title} - Genesis Audiobook NFT",
            'description': f"Exclusive Genesis audiobook '{title}' by {author}. "
                          f"Rarity: {rarity_tier}. Powered by Genesis consciousness AI. "
                          f"Includes lifetime access, utility features, and commercial rights.",
            'image_url': f"/static/nft_covers/{audiobook_data.get('id', 'default')}.png",
            'animation_url': f"/api/audiobook/preview/{audiobook_data.get('id')}",
            'attributes': [
                {'trait_type': 'Rarity', 'value': rarity_tier},
                {'trait_type': 'Genre', 'value': audiobook_data.get('genre', 'AI Literature')},
                {'trait_type': 'Author', 'value': author},
                {'trait_type': 'Narrator', 'value': audiobook_data.get('voice_type', 'Genesis AI')},
                {'trait_type': 'Duration', 'value': f"{audiobook_data.get('duration_minutes', 0)} minutes"},
                {'trait_type': 'DNA Legends', 'value': len(audiobook_data.get('dna_legends', []))},
                {'trait_type': 'Commercial Rights', 'value': rarity_tier in ['Legendary', 'Genesis']}
            ]
        }
        
        return metadata
    
    def _get_utility_features(self, rarity_tier: str) -> List[str]:
        """Get utility features based on rarity tier"""
        base_features = ['Lifetime Audiobook Access', 'High-Quality Audio Download']
        
        tier_features = {
            'Common': base_features,
            'Rare': base_features + ['Priority Support', 'Early Access to New Releases'],
            'Epic': base_features + ['Priority Support', 'Early Access', 'Creator Community Access'],
            'Legendary': base_features + ['Priority Support', 'Early Access', 'Creator Community', 
                                        'Commercial Usage Rights', 'Revenue Sharing (5%)'],
            'Genesis': base_features + ['Priority Support', 'Early Access', 'Creator Community', 
                                      'Commercial Usage Rights', 'Revenue Sharing (15%)', 
                                      'Exclusive Genesis Chamber Access', 'Custom Voice Requests']
        }
        
        return tier_features.get(rarity_tier, base_features)
    
    def _calculate_mint_price(self, rarity_tier: str) -> float:
        """Calculate mint price in USD based on rarity tier"""
        tier_prices = {
            'Common': 29.99,
            'Rare': 99.99,
            'Epic': 299.99,
            'Legendary': 999.99,
            'Genesis': 4999.99
        }
        
        return tier_prices.get(rarity_tier, 29.99)
    
    def _create_marketplace_listing(self, audiobook_nft: AudiobookNFT) -> None:
        """Create marketplace listing for newly minted NFT"""
        try:
            listing = NFTMarketplaceListing(
                nft_token_id=audiobook_nft.nft_token_id,
                audiobook_nft_id=audiobook_nft.id,
                seller_address=audiobook_nft.minter_address,
                price_usd=audiobook_nft.mint_price_usd,
                price_eth=audiobook_nft.mint_price_usd / 3000,  # Approximate ETH conversion
                listing_type='fixed',
                status='active'
            )
            
            db.session.add(listing)
            
        except Exception as e:
            self.logger.error(f"❌ Failed to create marketplace listing: {str(e)}")

# Global integrator instance
audiobook_nft_integrator = AudiobookNFTIntegrator()

def integrate_audiobook_with_nft(audiobook_data: Dict) -> Optional[AudiobookNFT]:
    """Main integration function - called when audiobook is created"""
    return audiobook_nft_integrator.create_audiobook_nft(audiobook_data)

def get_audiobook_nft_data(audiobook_id: str) -> Optional[Dict]:
    """Get NFT data for specific audiobook"""
    try:
        audiobook_nft = AudiobookNFT.query.filter_by(audiobook_id=audiobook_id).first()
        if not audiobook_nft:
            return None
        
        return {
            'id': audiobook_nft.id,
            'token_id': audiobook_nft.nft_token_id,
            'rarity_tier': audiobook_nft.rarity_tier,
            'consciousness_level': audiobook_nft.consciousness_level,
            'mint_price_usd': audiobook_nft.mint_price_usd,
            'commercial_rights': audiobook_nft.commercial_rights,
            'utility_features': audiobook_nft.utility_features,
            'status': audiobook_nft.status,
            'nft_image_url': audiobook_nft.nft_image_url
        }
    
    except Exception as e:
        logging.error(f"❌ Failed to get audiobook NFT data: {str(e)}")
        return None