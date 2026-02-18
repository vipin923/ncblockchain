from EllepticCurve.EllepticCurve import PrivateKey
from Script import Script
from util.util import int_to_little_endian, bytes_need, decode_base58, little_endian_to_int,encode_variant,hash256
import json
Zero_hash = b'\0' * 32
Reward = 50
Private_Key = '96095746339851482012448220515991722998598708593505994918330899286868378697977'
Miner_Address = '1GNeBdQuvAA7LTd2dj7EGhXTE8Gxq7PukJ'
SIGH_HASH = 1


class CoinBaseTx:
    def __init__(self, block_height):
        self.b_height_int_into_lendian = int_to_little_endian(block_height, bytes_need(block_height))

    def coin_base_transaction(self):
        prev_tx = Zero_hash
        prev_index = 0xffffffff

        tx_input = []
        tx_input.append(TxInput(prev_tx, prev_index))
        tx_input[0].script_sign.cmds.append(self.b_height_int_into_lendian)

        tx_out = []
        target_amount = Reward * 100000000
        target_h160 = decode_base58(Miner_Address)
        target_script = Script.p2pkey_script(target_h160)
        tx_out.append(TxOutput(amount=target_amount, script_publickey=target_script))
        coinbase_tx = Transactions(1,tx_input, tx_out, 0)
        coinbase_tx.TrnsId = coinbase_tx.id()

        return coinbase_tx
COINBASE_PREV_TX = b'\x00' * 32
COINBASE_PREV_INDEX = 0xffffffff

class Transactions:
    def __init__(self, version, tx_input, tx_out, lock_time):
        self.version = version
        self.tx_input = tx_input
        self.tx_out = tx_out
        self.lock_time = lock_time

    def id(self):
        return self.hash().hex()
    def hash(self):
        return hash256(self.serialize())[::-1]


    def serialize(self):
        result = int_to_little_endian(self.version,4)
        result += encode_variant(len(self.tx_input))

        for tx_input in self.tx_input:
            result += tx_input.serialize()

        result += encode_variant(len(self.tx_out))

        for tx_out in self.tx_out:
            result += tx_out.serialize()
        result +=  int_to_little_endian(self.lock_time,4)
        return result

    def sigh_hash(self,input_index,script_publickey):
        s = int_to_little_endian(self.version,4)
        s += encode_variant(len(self.tx_input))

        for i,tx_input in enumerate(self.tx_input):
            if i == input_index:
                s += TxInput(tx_input.prev_index,tx_input.prev_index,script_publickey).serialize()
            else:
                s += TxInput(tx_input.prev_index,tx_input.prev_index).serialize()
        s += encode_variant(len(self.tx_out))

        for tx_outs in self.tx_out:
            s += tx_outs.serialize()

        s += int_to_little_endian(self.lock_time,4)
        s += int_to_little_endian(SIGH_HASH,4)
        h256 = hash256(s)
        return int.from_bytes(h256,'big')





    def sign_input(self,input_index,private_key,script_publickey):
       z = self.sigh_hash(input_index,script_publickey)
       der = private_key.sign(z).der()
       sig = der + SIGH_HASH.to_bytes(1,'big')
       sec = private_key.point.sec()
       self.tx_input[input_index].script_sig = Script([sig, sec])





    def is_coinbase(self):
        if len(self.tx_input) != 1:
            return False
        first_input = self.tx_input[0]
        if first_input.prev_tx != COINBASE_PREV_TX:
            return False
        if first_input.prev_index != COINBASE_PREV_INDEX:
            return False
        return True

    def to_dict(self):
        if self.is_coinbase():
            self.tx_input[0].prev_tx = self.tx_input[0].prev_tx.hex()
            self.tx_input[0].script_sign.cmds[0] = little_endian_to_int(self.tx_input[0].script_sign.cmds[0])
            self.tx_input[0].script_sign = self.tx_input[0].script_sign.__dict__

        self.tx_input[0] = self.tx_input[0].__dict__

        self.tx_out[0].script_publickey.cmds[2] = self.tx_out[0].script_publickey.cmds[2].hex()
        self.tx_out[0].script_publickey = self.tx_out[0].script_publickey.__dict__
        self.tx_out[0] = self.tx_out[0].__dict__

        return self.__dict__


class TxInput:
    def __init__(self, prev_tx, prev_index, script_sign=None, sequence=0xffffffff):
        self.prev_tx = prev_tx
        self.prev_index = prev_index
        if script_sign is None:
            self.script_sign = Script()
        else:
            self.script_sign = script_sign
        self.sequence = sequence

    def serialize(self):
        result = self.prev_tx[::-1]
        result += int_to_little_endian(self.prev_tx,4)
        result += self.script_sign.serialize()
        result += int_to_little_endian(self.sequence,4)
        return result




class TxOutput:
    def __init__(self, amount, script_publickey):
        self.amount = amount
        self.script_publickey = script_publickey

    def serialize(self):
        result = int_to_little_endian(self.amount,8)
        result += self.script_publickey.serialize()
        return result

