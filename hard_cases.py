"""Harder cases: each page has several rules or an exception.

Every text is made up. Each entry is (page, summary that agrees, summary that contradicts it).
"""

HARD = {
    "en": [
        ("Orders under €40 pay €4.90 shipping. Orders of €40 or more ship free, except to the islands, where shipping is always €9.50. Shop pick-up is free for any order.",
         "A €55 order to the islands pays €9.50 for shipping.",
         "Spend €55 and shipping is free wherever you live."),
        ("Orders placed by 14:00 on a working day leave the same day. Later orders leave on the next working day. We do not work on Saturdays, Sundays or public holidays.",
         "Order on a Friday at 15:00 and your parcel leaves on Monday, unless Monday is a public holiday.",
         "Order on a Friday at 15:00 and your parcel leaves on Saturday."),
        ("The 10% welcome discount is for first orders over €30. It cannot be used with other codes and does not apply to gift cards.",
         "A first order of €50 in notebooks, with only the welcome discount, gets €5 off.",
         "A first order of one €50 gift card, with only the welcome discount, gets €5 off."),
        ("Unused items can be returned within 30 days of delivery. Personalised notebooks cannot be returned unless they arrive damaged. The customer pays return postage, except for items that arrive damaged.",
         "If a personalised notebook arrives damaged, you can return it that week and we pay the postage.",
         "If a personalised notebook arrives damaged, you can return it that week but you pay the postage."),
    ],
    "pt": [
        ("A subscrição envia uma caixa por mês. Podes cancelar até 5 dias antes da próxima cobrança. Depois desse prazo, a caixa desse mês ainda é cobrada e enviada.",
         "Se cancelares 2 dias antes da cobrança, ainda recebes a caixa desse mês.",
         "Podes cancelar até à véspera da cobrança sem pagar a caixa desse mês."),
        ("Cada pedido tem no mínimo 6 cadernos, que podem ser de modelos diferentes. As canetas não contam para o mínimo. As contas de empresa podem encomendar a partir de 1 caderno.",
         "Um cliente particular pode encomendar 4 cadernos lisos e 2 pautados.",
         "Um cliente particular pode encomendar 4 cadernos e 2 canetas."),
        ("Ao comprares 3 cadernos, o mais barato é grátis. A oferta é válida de 1 a 15 de março, só na loja online, e uma vez por cliente.",
         "A 10 de março, na primeira vez que usas a oferta online, 3 cadernos de 5 €, 7 € e 9 € ficam por 16 €.",
         "A 10 de março, na primeira vez que usas a oferta online, 3 cadernos de 5 €, 7 € e 9 € ficam por 12 €."),
        ("No Porto entregamos de segunda a sexta, das 18h às 21h. Em Lisboa entregamos só à terça e à quinta, no mesmo horário. No resto do país, a entrega é em dias úteis, das 9h às 18h.",
         "Em Lisboa podes receber à quinta, às 19h.",
         "Em Lisboa podes receber à sexta, às 19h."),
    ],
    "es": [
        ("El papel de nuestros cuadernos lleva un 80 % de fibra reciclada y la tapa es de cartón reciclado. El cuaderno de acuarela es la excepción en el papel: es de algodón, sin fibra reciclada.",
         "El cuaderno de acuarela tiene tapa de cartón reciclado y papel de algodón.",
         "Todos nuestros cuadernos llevan papel con un 80 % de fibra reciclada."),
        ("Ganas 1 punto por cada euro gastado en productos. Los gastos de envío no suman puntos. Al llegar a 100 puntos recibes un vale de 5 €.",
         "Si empiezas de cero, un pedido de 96 € en productos y 6 € de envío todavía no te da el vale.",
         "Si empiezas de cero, un pedido de 96 € en productos y 6 € de envío ya te da el vale."),
        ("Abrimos de lunes a sábado, de 10 a 19 h. En agosto cerramos los sábados y el resto de días abrimos solo de 10 a 14 h. Los festivos no abrimos.",
         "Un miércoles de agosto que no sea festivo puedes venir a las 13 h.",
         "Un miércoles de agosto que no sea festivo puedes venir a las 17 h."),
        ("Los talleres son gratis para socios y cuestan 12 € para el resto. Los menores de 16 años no pagan, pero deben venir con un adulto, que paga su entrada si no es socio.",
         "Una madre que no es socia y su hijo de 10 años pagan 12 € en total.",
         "Una madre que no es socia y su hijo de 10 años entran gratis."),
    ],
}
