import json

import websocket
import bitstamp.client

import credenciais


def cliente():
    trading_client = bitstamp.client.Trading(username=credenciais.USERNAME, 
                                             key=credenciais.KEY, 
                                             secret=credenciais.SECRET)


def vender(quantidade):
    trading_client = cliente()
    trading_client.sell_market_order(quantidade)


def comprar(quantidade):
    trading_client = cliente()
    trading_client.buy_market_order(quantidade)


def ao_abrir(ws):
    print("Abriu a conexão")

    json_subscribe = """
{
    "event": "bts:subscribe",
    "data": {
        "channel": "live_trades_btcusd"
    }
}
"""
    ws.send(json_subscribe)


def ao_fechar(ws):
    print("Fechou a conexão")


def erro(ws, erro):
    print("Deu erro")
    print(erro)


def ao_receber_mensagem(ws, mensagem):
    mensagem = json.loads(mensagem)
    price = float(mensagem['data']['price'])
    print(price)

    if price > 70000:
        vender()
    elif price < 61000:
        comprar()
    else:
        print("Aguardando variação de mercado...")

if __name__ == "__main__":
    ws = websocket.WebSocketApp("wss://ws.bitstamp.net",
                                on_open=ao_abrir,
                                on_close=ao_fechar,
                                on_message=ao_receber_mensagem,
                                on_error=erro)
    ws.run_forever()