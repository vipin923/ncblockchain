import time
from time import sleep

from util.util import decode_base58
from Script import Script
from transaction import TxInput,TxOutput,Transactions
from EllepticCurve.EllepticCurve import PrivateKey


class SendNcCoin:
    def __init__(self,to_amount,from_amount,amount,UTXOS):
        self.Coin = 100000000
        self.to_amount = to_amount
        self.from_amount = from_amount
        self.amount = amount * self.Coin
        self.utxos = UTXOS

    def script_public(self,public_address):
       h160 = decode_base58(public_address)
       script_publickey = Script().p2pkey_script(h160)
       return script_publickey

    def get_private_key(self):
        private_keys = '96095746339851482012448220515991722998598708593505994918330899286868378697977'
        return private_keys

    def prepare_trans_input(self):
        trans_input = []
        self.total = 0
        """Convert Public Address into Public Hash to find tx_outs that are locked to this hash"""
        self.from_address_script_publickey = self.script_public(self.from_amount)
        self.from_publickey_hash = self.from_address_script_publickey.cmds[2]

        new_utxos = {}

        try:
            while len(new_utxos) < 1:
                new_utxos = dict(self.utxos)
                time.sleep(2)
        except Exception as e:
            print(f'Error While Converting Managing Dict')


        for TxByte in new_utxos:
            if self.total < self.amount:
                tx_obj = new_utxos[TxByte]

                for index, tx_output in enumerate(tx_obj.tx_outputs):
                  if tx_output.script_publickey.cmds[2] == self.from_publickey_hash:
                     self.total += tx_output.amount
                     prev_trans = bytes.fromhex(tx_obj.id())
                     trans_input.append(TxInput(prev_trans,index))
            else:
                break

        self.is_enough_balance = True

        if self.total < self.amount:
           self.is_enough_balance = False

        return trans_input








    def prepare_trans_output(self):
        TxOutputs = []
        to_script_publickey = self.script_public(self.to_amount)
        TxOutputs.append(TxOutput(self.amount,to_script_publickey))

        self.fee = self.Coin
        self.change_amount = self.total + self.amount - self.fee

        TxOutputs.append(TxOutput(self.change_amount,self.from_address_script_publickey))
        return TxOutputs

    def sign_key(self):
        secret = self.get_private_key()
        private = PrivateKey(secret = secret)
        for index, trans_input in enumerate(self.trans_input):
            self.tx_obj.sign_input(index,private,self.from_address_script_publickey)

        return True

    def prepare_transaction(self):
        self.trans_input =  self.prepare_trans_input()
        if self.is_enough_balance:
            self.TxOutputs = self.prepare_trans_output()
            self.tx_obj = Transactions(1,self.trans_input,self.TxOutputs,0)
            self.sign_key()
            return True
        return False


