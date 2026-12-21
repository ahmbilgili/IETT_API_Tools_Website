import os

import requests
import zeep
from zeep.transports import Transport


def proxied_client(wsdl):
    """Zeep client that sends its requests through IETT_PROXY_URL, or directly if it's unset.

    Archive scripts must not use this, their requests are always sent directly.
    """
    session = requests.Session()
    proxy = os.getenv("IETT_PROXY_URL")
    if proxy:
        session.proxies = {"http": proxy, "https": proxy}
    return zeep.Client(wsdl=wsdl, transport=Transport(session=session, timeout=15, operation_timeout=30))
