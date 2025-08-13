from web3 import Web3
from app.config.settings import settings

class Web3Utils:
    def __init__(self):
        self.w3 = Web3(Web3.HTTPProvider(settings.SEPOLIA_RPC_URL))
        if not self.w3.is_connected():
            raise Exception("Không kết nối được với Sepolia testnet")
        
        self.app_address = None
        if settings.APP_PRIVATE_KEY:
            self.app_address = self.w3.eth.account.from_key(settings.APP_PRIVATE_KEY).address
    
    def send_eth_transaction(self, to_address: str, amount_eth: float) -> str:
        """Send ETH transaction to the specified address"""
        if not self.app_address or not settings.APP_PRIVATE_KEY:
            raise Exception("App private key not configured")
        
        nonce = self.w3.eth.get_transaction_count(self.app_address)
        tx = {
            'nonce': nonce,
            'to': to_address,
            'value': self.w3.to_wei(amount_eth, 'ether'),
            'gas': 21000,
            'gasPrice': self.w3.to_wei(settings.GAS_PRICE_GWEI, 'gwei'),
            'chainId': settings.CHAIN_ID
        }
        
        signed_tx = self.w3.eth.account.sign_transaction(tx, settings.APP_PRIVATE_KEY)
        tx_hash = self.w3.eth.send_raw_transaction(signed_tx.rawTransaction)
        return tx_hash.hex()
    
    def get_balance(self, address: str) -> float:
        """Get ETH balance for an address"""
        balance_wei = self.w3.eth.get_balance(address)
        return self.w3.from_wei(balance_wei, 'ether')
    
    def is_address_valid(self, address: str) -> bool:
        """Check if an Ethereum address is valid"""
        return self.w3.is_address(address)

# Global Web3 instance
web3_utils = Web3Utils()
