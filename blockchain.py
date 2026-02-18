import sys
import os
sys.path.append(os.getcwd())
from block import Block
from blockheader import BlockHeader
from util.util import hash256
from Database.database import BlockchainDb
from transaction import CoinBaseTx
import time
Zero_hash = '0' * 64
VERSION = 1

class Blockchain:
    def __init__(self):
        pass

    def write_on_disk(self,block):
        block_chain_db = BlockchainDb()
        block_chain_db.write(block)

    def fetch_last_block(self):
        block_chain_db = BlockchainDb()
        return block_chain_db.lastBlock()



    def genesis_block(self):
        block_height = 0
        prev_hash_block = Zero_hash
        self.add_block(block_height,prev_hash_block)

    def add_block(self,block_height,prev_block):
        timestamp = int(time.time())
        coinbase_instance = CoinBaseTx(block_height)
        coinbase_transaction = coinbase_instance.coin_base_transaction()
        merkleRoot = coinbase_transaction.TrnsId
        bits = 'ffff001f'
        block_header = BlockHeader(VERSION,prev_block,merkleRoot,timestamp,bits)
        block_header.mine()
        print(f'Block {block_height} mined successfully with nonce in {block_header.nonce}')
        self.write_on_disk([Block(block_height ,1 , block_header.__dict__,1,coinbase_transaction).__dict__])


    def main(self):
        last_block = self.fetch_last_block()
        if last_block is None:
            self.genesis_block()

        while True:
            Lastblock = self.fetch_last_block()
            BlockHeight = Lastblock["Height"] + 1
            prev_blockhash = Lastblock['BlockHeader']['blockHash']
            self.add_block(BlockHeight,prev_blockhash)


if __name__ == "__main__":
    block_chain = Blockchain()
    block_chain.main()






