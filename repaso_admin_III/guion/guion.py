# -*- coding: utf-8 -*-
"""Guion por escenas del video «Repaso de contenidos · Administración III medio».

Cada escena tiene una lista de frases (locución, pantalla):
  - locución: lo que dice la voz (cifras en palabras, pronunciación fonética).
  - pantalla: lo que se lee en subtítulos (cifras en números, siglas correctas).
"""

SCENES = [
    # ---------------------------------------------------------------- INTRO
    dict(id="s00", cap=0, titulo="Intro", visual="Portada con logos sobre clip del taller de Rumbo Sur.",
         frases=[
             ("¡Hola, queridos!", "¡Hola, queridos!"),
             ("Bienvenidos a este repaso de los contenidos que trabajamos este año en los abepe de Administración.",
              "Bienvenidos a este repaso de los contenidos que trabajamos este año en los ABP de Administración."),
             ("Nos acompaña Rumbo Sur, ese pe a, una pyme chilena que fabrica mochilas con material reciclado.",
              "Nos acompaña Rumbo Sur SpA, una pyme chilena que fabrica mochilas con material reciclado."),
             ("¡Vamos!", "¡Vamos!"),
         ]),
    # ------------------------------------------------- 1 PROCESOS ADMINISTRATIVOS
    dict(id="s01", cap=1, titulo="Misión, visión y valores", visual="Clip equipo en oficina + tarjetas Misión/Visión/Valores.",
         frases=[
             ("Partimos con los Procesos Administrativos.", "Partimos con los Procesos Administrativos."),
             ("La misión dice qué hace hoy la empresa y para quién.", "La misión dice qué hace hoy la empresa y para quién."),
             ("La visión describe lo que quiere llegar a ser.", "La visión describe lo que quiere llegar a ser."),
             ("Y los valores guían cómo trabaja.", "Y los valores guían cómo trabaja."),
             ("Ojo, queridos: un valor se demuestra con una conducta.",
              "Ojo, queridos: un valor se demuestra con una conducta."),
             ("Por ejemplo, en Rumbo Sur, la transparencia es informar el origen de cada material.",
              "Por ejemplo, en Rumbo Sur, la transparencia es informar el origen de cada material."),
         ]),
    dict(id="s02", cap=1, titulo="Áreas funcionales", visual="Gráfico 4 áreas: silos vs alineación.",
         frases=[
             ("Rumbo Sur se organiza en cuatro áreas funcionales: Gestión de Personas, Administración y Finanzas, Operaciones y Logística, y Marketing.",
              "Rumbo Sur se organiza en 4 áreas funcionales: Gestión de Personas, Administración y Finanzas, Operaciones y Logística, y Marketing."),
             ("Si cada área trabaja por su cuenta, hablamos de trabajo en silos: se duplican esfuerzos y se pierde información.",
              "Si cada área trabaja por su cuenta, hablamos de trabajo en silos: se duplican esfuerzos y se pierde información."),
             ("Lo contrario es la alineación: todas empujan hacia los mismos objetivos.",
              "Lo contrario es la alineación: todas empujan hacia los mismos objetivos."),
         ]),
    dict(id="s03", cap=1, titulo="Cómo se escribe una actividad", visual="Fórmula verbo + qué + resultado, con ejemplo.",
         frases=[
             ("¿Cómo se escribe una actividad?", "¿Cómo se escribe una actividad?"),
             ("Verbo de acción, más lo que se hará, más un resultado esperado comprobable.",
              "Verbo de acción, más lo que se hará, más un resultado esperado comprobable."),
             ("Por ejemplo: capacitar al equipo de costura en telas recicladas, logrando que cada persona confeccione una mochila sin fallas.",
              "Por ejemplo: «Capacitar al equipo de costura en telas recicladas, logrando que cada persona confeccione una mochila sin fallas»."),
         ]),
    dict(id="s04", cap=1, titulo="Objetivos SMART", visual="Letras SMART + tabla objetivo / KPI / meta.",
         frases=[
             ("Los objetivos deben ser esmart: específicos, medibles, alcanzables, relevantes y con plazo.",
              "Los objetivos deben ser SMART: específicos, medibles, alcanzables, relevantes y con plazo."),
             ("Cada uno lleva un ka pe i, o indicador, y una meta.",
              "Cada uno lleva un KPI, o indicador, y una meta."),
             ("De corto plazo: capacitar al cien por ciento del personal antes del treinta de marzo.",
              "De corto plazo: capacitar al 100 % del personal antes del 30 de marzo."),
             ("De largo plazo: aumentar en un veinte por ciento las ventas de la línea reciclada durante el dos mil veintisiete.",
              "De largo plazo: aumentar en un 20 % las ventas de la línea reciclada durante 2027."),
         ]),
    dict(id="s05", cap=1, titulo="Carta Gantt", visual="Clip pizarra + carta Gantt animada.",
         frases=[
             ("Luego, la estrategia se programa en actividades.", "Luego, la estrategia se programa en actividades."),
             ("Cada una con responsable, fechas de inicio y término, recursos e indicador de avance.",
              "Cada una con responsable, fechas de inicio y término, recursos e indicador de avance."),
             ("Y se dibuja en una carta Gantt: cada barra muestra cuánto dura una actividad y cuáles ocurren a la vez.",
              "Y se dibuja en una carta Gantt: cada barra muestra cuánto dura una actividad y cuáles ocurren a la vez."),
         ]),
    # ------------------------------------------------------------- 2 IMPORTACIÓN
    dict(id="s06", cap=2, titulo="Etapas de la importación", visual="Clip puerto + línea de 4 etapas.",
         frases=[
             ("Segundo tema: Importación.", "Segundo tema: Importación."),
             ("Rumbo Sur importa tela reciclada, y toda importación tiene cuatro etapas: negociación y compra, transporte internacional, despacho en Aduanas, y recepción y venta.",
              "Rumbo Sur importa tela reciclada, y toda importación tiene 4 etapas: negociación y compra, transporte internacional, despacho en Aduanas, y recepción y venta."),
         ]),
    dict(id="s07", cap=2, titulo="Documentos", visual="Clip agente de aduana + tabla de documentos que se llena.",
         frases=[
             ("La factura comercial la emite el proveedor en la compra, y acredita qué se vendió y a qué precio.",
              "La factura comercial la emite el proveedor en la compra, y acredita qué se vendió y a qué precio."),
             ("El Bill of Lading lo emite la naviera en el transporte: es el contrato de transporte y comprueba el embarque.",
              "El Bill of Lading lo emite la naviera en el transporte: es el contrato de transporte y comprueba el embarque."),
             ("La póliza de seguro, de la aseguradora, protege la carga durante el viaje.",
              "La póliza de seguro, de la aseguradora, protege la carga durante el viaje."),
             ("El certificado de origen acredita dónde se fabricó la mercancía.",
              "El certificado de origen acredita dónde se fabricó la mercancía."),
             ("Y en el despacho, el agente de aduana presenta la din, la Declaración de Ingreso, ante el Servicio Nacional de Aduanas.",
              "Y en el despacho, el agente de aduana presenta la DIN, la Declaración de Ingreso, ante el Servicio Nacional de Aduanas."),
         ]),
    dict(id="s08", cap=2, titulo="Conversión de divisas", visual="3 pasos de conversión + Banco Central.",
         frases=[
             ("Para pagar al proveedor convertimos divisas en tres pasos: identificar el monto en moneda extranjera, consultar el tipo de cambio, y multiplicar ambos para obtener los pesos.",
              "Para pagar al proveedor convertimos divisas en 3 pasos: identificar el monto en moneda extranjera, consultar el tipo de cambio, y multiplicar ambos para obtener los pesos."),
             ("Esto lo regula el Banco Central, con la Ley dieciocho mil ochocientos cuarenta y el Compendio de Normas de Cambios Internacionales.",
              "Esto lo regula el Banco Central, con la Ley 18.840 y el Compendio de Normas de Cambios Internacionales."),
         ]),
    dict(id="s09", cap=2, titulo="FOB y CIF", visual="Clip barco + línea FOB/CIF con punto «a bordo».",
         frases=[
             ("Ahora, fob y sif.", "Ahora, FOB y CIF."),
             ("En ambos, el riesgo pasa al comprador cuando la carga queda a bordo en el puerto de origen.",
              "En ambos, el riesgo pasa al comprador cuando la carga queda a bordo en el puerto de origen."),
             ("La diferencia es quién paga: en fob, el comprador contrata y paga el flete y el seguro; en sif, los paga el vendedor hasta el puerto de destino.",
              "La diferencia es quién paga: en FOB, el comprador contrata y paga el flete y el seguro; en CIF, los paga el vendedor hasta el puerto de destino."),
         ]),
    dict(id="s10", cap=2, titulo="Costo de importación", visual="Cascada de costos USD → CLP.",
         frases=[
             ("Calculemos.", "Calculemos."),
             ("Ex fábrica, diez mil dólares, más flete, ochocientos, y seguro, doscientos: valor sif de once mil dólares.",
              "Ex fábrica, USD 10.000, más flete, USD 800, y seguro, USD 200: valor CIF de USD 11.000."),
             ("Por un tipo de cambio de novecientos pesos, la base imponible es de nueve millones novecientos mil pesos.",
              "Por un tipo de cambio de $900, la base imponible es de $9.900.000."),
             ("El ad valorem, del seis por ciento, suma quinientos noventa y cuatro mil pesos.",
              "El ad valorem, del 6 %, suma $594.000."),
             ("Así, el costo total de importación es de diez millones cuatrocientos noventa y cuatro mil pesos.",
              "Así, el costo total de importación es de $10.494.000."),
             ("Y el iva de importación, diecinueve por ciento sobre sif más ad valorem, es de un millón novecientos noventa y tres mil ochocientos sesenta pesos, que se usa como crédito fiscal.",
              "Y el IVA de importación, 19 % sobre CIF + ad valorem, es de $1.993.860, que se usa como crédito fiscal."),
         ]),
    # ------------------------------------------------ 3 IVA, LIBROS Y CENTRALIZACIÓN
    dict(id="s11", cap=3, titulo="Debe, Haber y tipos de IVA", visual="Clip contadora + cuenta T + tarjetas IVA CF / DF.",
         frases=[
             ("Tercer tema: iva, libros y centralización.", "Tercer tema: IVA, libros y centralización."),
             ("Toda cuenta tiene un Debe, a la izquierda, y un Haber, a la derecha.",
              "Toda cuenta tiene un Debe, a la izquierda, y un Haber, a la derecha."),
             ("Según el Decreto Ley ochocientos veinticinco, el iva de las compras es crédito fiscal, un activo; y el iva de las ventas es débito fiscal, un pasivo.",
              "Según el DL 825, el IVA de las compras es crédito fiscal, un activo; y el IVA de las ventas es débito fiscal, un pasivo."),
         ]),
    dict(id="s12", cap=3, titulo="Libros de compras y ventas", visual="Tabla del libro de compras que se llena.",
         frases=[
             ("En los libros de compras y ventas, el iva es el neto por diecinueve por ciento, y el total, el neto más el iva.",
              "En los libros de compras y ventas, el IVA es el neto × 19 %, y el total, el neto + el IVA."),
             ("Un neto de un millón de pesos da un iva de ciento noventa mil y un total de un millón ciento noventa mil pesos.",
              "Un neto de $1.000.000 da un IVA de $190.000 y un total de $1.190.000."),
             ("Ojo: la boleta de honorarios y las compras con boleta no van al libro de compras.",
              "Ojo: la boleta de honorarios y las compras con boleta no van al libro de compras."),
         ]),
    dict(id="s13", cap=3, titulo="Resultado del mes", visual="Barras débito vs crédito → IVA por pagar, F29.",
         frases=[
             ("Al cierre del mes: débito, cuatrocientos mil pesos; crédito, trescientos mil.",
              "Al cierre del mes: débito, $400.000; crédito, $300.000."),
             ("La diferencia, cien mil pesos, es iva por pagar, y se declara en el Formulario veintinueve.",
              "La diferencia, $100.000, es IVA por pagar, y se declara en el Formulario 29."),
             ("Si el crédito fuera mayor, el remanente pasa al mes siguiente.",
              "Si el crédito fuera mayor, el remanente pasa al mes siguiente."),
         ]),
    dict(id="s14", cap=3, titulo="Asiento de centralización", visual="Asiento Debe/Haber que se completa y cuadra.",
         frases=[
             ("En el asiento de centralización, el iva débito fiscal va al Debe; el crédito fiscal, al Haber; y la diferencia, al Haber como iva por pagar, un pasivo.",
              "En el asiento de centralización, el IVA débito fiscal va al Debe; el crédito fiscal, al Haber; y la diferencia, al Haber como IVA por pagar, un pasivo."),
             ("Cuatrocientos mil en el Debe, cuatrocientos mil en el Haber: asiento cuadrado.",
              "$400.000 en el Debe, $400.000 en el Haber: asiento cuadrado."),
             ("Si hubiera remanente, iría al Debe como remanente de iva crédito fiscal, un activo.",
              "Si hubiera remanente, iría al Debe como remanente de IVA crédito fiscal, un activo."),
         ]),
    # -------------------------------------------------- 4 ESTADOS FINANCIEROS
    dict(id="s15", cap=4, titulo="Activo, pasivo y patrimonio", visual="Balanza A = P + Pat; corriente / no corriente.",
         frases=[
             ("Cuarto tema: Estados financieros.", "Cuarto tema: Estados financieros."),
             ("La base es la ecuación contable: activo igual a pasivo más patrimonio.",
              "La base es la ecuación contable: activo = pasivo + patrimonio."),
             ("Lo que la empresa tiene es igual a lo que debe a terceros más lo que pertenece a los dueños.",
              "Lo que la empresa tiene es igual a lo que debe a terceros más lo que pertenece a los dueños."),
             ("Y se separan en corrientes, de hasta un año, y no corrientes, como las máquinas de coser.",
              "Y se separan en corrientes, de hasta 1 año, y no corrientes, como las máquinas de coser."),
         ]),
    dict(id="s16", cap=4, titulo="Estado de Resultados", visual="Barras en cascada del Estado de Resultados.",
         frases=[
             ("El Estado de Resultados, según la nic uno, se lee en cascada.", "El Estado de Resultados, según la NIC 1, se lee en cascada."),
             ("Ventas, treinta millones de pesos, menos costo de ventas, dieciocho millones: margen bruto de doce millones.",
              "Ventas, $30.000.000, menos costo de ventas, $18.000.000: margen bruto de $12.000.000."),
             ("Menos gastos, cinco millones: utilidad antes de impuesto de siete millones.",
              "Menos gastos, $5.000.000: utilidad antes de impuesto de $7.000.000."),
             ("Menos el impuesto del veintisiete por ciento, un millón ochocientos noventa mil: utilidad neta de cinco millones ciento diez mil pesos.",
              "Menos el impuesto del 27 %, $1.890.000: utilidad neta de $5.110.000."),
         ]),
    dict(id="s17", cap=4, titulo="Indicadores e interpretación", visual="Tarjetas de indicadores con interpretación.",
         frases=[
             ("Margen neto: diecisiete por ciento; de cada cien pesos que vende, Rumbo Sur gana diecisiete.",
              "Margen neto: 17 %; de cada $100 que vende, Rumbo Sur gana $17."),
             ("Liquidez corriente: doce millones dividido por seis millones, dos coma cero; tiene dos pesos por cada peso que debe a corto plazo.",
              "Liquidez corriente: $12.000.000 ÷ $6.000.000 = 2,0; tiene $2 por cada $1 que debe a corto plazo."),
             ("Capital de trabajo: seis millones de pesos para operar.", "Capital de trabajo: $6.000.000 para operar."),
             ("Eso es interpretar, queridos: decir qué significa cada número para la empresa.",
              "Eso es interpretar, queridos: decir qué significa cada número para la empresa."),
         ]),
    # -------------------------------------------------- 5 ATENCIÓN DE CLIENTES
    dict(id="s18", cap=5, titulo="Cliente interno", visual="Clip dos áreas + tabla necesidad / reclamo / solución.",
         frases=[
             ("Quinto tema: Atención de Clientes.", "Quinto tema: Atención de Clientes."),
             ("El cliente interno es cada área que recibe el trabajo de otra.",
              "El cliente interno es cada área que recibe el trabajo de otra."),
             ("De cada una identificamos su necesidad, su reclamo y la solución esperada.",
              "De cada una identificamos su necesidad, su reclamo y la solución esperada."),
             ("Operaciones necesita la tela a tiempo, reclama que las órdenes de compra se aprueban tarde, y espera que se aprueben en dos días.",
              "Operaciones necesita la tela a tiempo, reclama que las órdenes de compra se aprueban tarde, y espera que se aprueben en 2 días."),
         ]),
    dict(id="s19", cap=5, titulo="Niveles del conflicto", visual="Cuatro círculos concéntricos de niveles.",
         frases=[
             ("El conflicto tiene cuatro niveles: intrapersonal, interpersonal, intragrupal e intergrupal.",
              "El conflicto tiene 4 niveles: intrapersonal, interpersonal, intragrupal e intergrupal."),
             ("Entre áreas de una empresa, el conflicto es intergrupal.",
              "Entre áreas de una empresa, el conflicto es intergrupal."),
         ]),
    dict(id="s20", cap=5, titulo="Técnicas de resolución", visual="Escalera de 5 técnicas según quién decide.",
         frases=[
             ("Hay cinco técnicas de resolución, según quién decide.",
              "Hay 5 técnicas de resolución, según quién decide."),
             ("En la negociación y la mediación deciden las partes; en la mediación, con un tercero que facilita.",
              "En la negociación y la mediación deciden las partes; en la mediación, con un tercero que facilita."),
             ("En la conciliación, el tercero propone; en el arbitraje decide un árbitro; y en el juicio, un tribunal.",
              "En la conciliación, el tercero propone; en el arbitraje decide un árbitro; y en el juicio, un tribunal."),
             ("Entre áreas se recomiendan la negociación o la mediación.",
              "Entre áreas se recomiendan la negociación o la mediación."),
         ]),
    dict(id="s21", cap=5, titulo="Reunión de sinergia", visual="Clip reunión con tensión → acuerdo + temario, acta y acuerdo.",
         frases=[
             ("Para eso sirve la reunión de sinergia.", "Para eso sirve la reunión de sinergia."),
             ("Su temario indica asistentes, quién modera, el objetivo y los temas; durante ella se escribe un acta.",
              "Su temario indica asistentes, quién modera, el objetivo y los temas; durante ella se escribe un acta."),
             ("Y termina con un acuerdo: qué, quién, cuándo y cómo se comprueba.",
              "Y termina con un acuerdo: qué, quién, cuándo y cómo se comprueba."),
             ("Por ejemplo: Finanzas aprobará cada orden de compra en dos días hábiles, desde el lunes, y se comprobará con un registro semanal.",
              "Por ejemplo: Finanzas aprobará cada orden de compra en 2 días hábiles, desde el lunes, y se comprobará con un registro semanal."),
         ]),
    # ---------------------------------------------------------------- CIERRE
    dict(id="s22", cap=6, titulo="Cierre", visual="Resumen de 5 temas + frase final + logos.",
         frases=[
             ("Hoy repasamos cinco temas: Procesos Administrativos, Importación, iva y centralización, Estados financieros y Atención de Clientes.",
              "Hoy repasamos 5 temas: Procesos Administrativos, Importación, IVA y centralización, Estados financieros y Atención de Clientes."),
             ("Vuelve a mirar los gráficos y practica con los datos de Rumbo Sur.",
              "Vuelve a mirar los gráficos y practica con los datos de Rumbo Sur."),
             ("Recuerden, queridos: aprender bien hoy es trabajar mejor mañana.",
              "Recuerden, queridos: aprender bien hoy es trabajar mejor mañana."),
         ]),
]

CAPITULOS = {
    1: "Procesos Administrativos",
    2: "Importación",
    3: "IVA, libros y centralización",
    4: "Estados financieros",
    5: "Atención de Clientes",
}


def locucion(scene):
    return " ".join(s for s, _ in scene["frases"])


if __name__ == "__main__":
    total = 0
    for sc in SCENES:
        t = locucion(sc)
        total += len(t)
        print(f"{sc['id']} cap{sc['cap']} {len(t):5d}  ~{len(t.split())/2.55:5.1f}s  {sc['titulo']}")
    print("TOTAL caracteres locución:", total)
    banned = [w for sc in SCENES for s, d in sc["frases"] for w in ("examen", "exámen") if w in (s + d).lower()]
    print("Palabras prohibidas:", banned or "ninguna")
