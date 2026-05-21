# from dataclasses import asdict
#
# import requests
# import pytest
# from routes.Routes import Routes
# from payloads.Payload import Payload
# import json
#
# new_product_id= None
# 
# class TestProduct:
#     @pytest.fixture(autouse=True)
#     def init_class_var(self,setup):
#         self.base_url = setup["base_url"]
#         self.config = setup["config_reader"]
#         self.payload = Payload().cart_payload()
#
#     def test_create_cart(self):
#         global new_product_id
#         res= requests.post(self.base_url+Routes.Create_Cart, json=asdict(self.payload))
#         assert res.status_code ==201
#         data=res.json()
#         print(json.dumps(data, indent=4))


