from util.util import hash256

class BlockHeader:
    def __init__(self,version,prev_blockhash,merkle_root,timestamp,bits):
        self.version = version
        self.prev_blockhash = prev_blockhash
        self.merkle_root = merkle_root
        self.timestamp = timestamp
        self.bits = bits
        self.nonce = 0
        self.blockHash = ''

    def mine(self):
        while(self.blockHash[0:4]) != '0000':
            self.blockHash = hash256(f"{self.version}{self.prev_blockhash}{self.merkle_root}{self.timestamp}{self.bits}{self.nonce}".encode()).hex()
            self.nonce += 1
            print(f' Mining Started: {self.nonce}',end = '\r')


