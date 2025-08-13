from sqlalchemy.orm import Session
from app.models.user import User
from app.schemas.conversion import ConversionRequest
from app.config.settings import settings
from app.utils.web3_utils import web3_utils

class ConversionService:
    @staticmethod
    def convert_points_to_eth(
        db: Session, 
        user: User, 
        request: ConversionRequest
    ) -> dict:
        """Convert points to ETH and send transaction"""
        # Calculate ETH amount
        amount_eth = request.points_to_convert * settings.CONVERSION_RATE
        
        # Deduct points from user
        user.points -= request.points_to_convert
        db.commit()
        
        # Send ETH transaction
        try:
            tx_hash = web3_utils.send_eth_transaction(
                user.ethereum_address, 
                amount_eth
            )
            
            return {
                "msg": f"Converted {request.points_to_convert} points to {amount_eth} ETH",
                "tx_hash": tx_hash,
                "amount_eth": amount_eth
            }
        except Exception as e:
            # Rollback points if transaction fails
            user.points += request.points_to_convert
            db.commit()
            raise Exception(f"Transaction failed: {str(e)}")
    
    @staticmethod
    def get_conversion_rate() -> float:
        """Get current conversion rate"""
        return settings.CONVERSION_RATE
