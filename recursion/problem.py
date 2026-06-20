'''
an ecommerce company wants to validate
1.product stock
2.payment status
3.delivery assress
raise exception if :
1.stock unavalible
2.payment failed
3.address is empty
if all validation pass:
print("Order succesfully placed")
'''
class order
    def __init__(
        self,
        stock,
        payment_status,
        address):
    self.stock=stock
    self.payment_status=payment_status    
    self.address=address
    def place_order(self):
        try:
            if self.stock<=0:
                raise outofStockError("Product unavailable")
            if not self.payment_status:
                raise PaymentFailedError("payment is failed")
            if self.address.strip()=="":
                raise InvalidAddressError("")
            payment = input("payment successful (Yes/NO)")
            payment = input("entre address")

            payment_status = payment == "yes"
            obj = order(
                stock
                