"""Genera preguntas.json: afirmaciones, posiciones de cada partido y fuentes.
Los textos de ayuda (explicación y ejemplo) están en textos.py.

Uso:  python build.py              (escribe preguntas.json en esta carpeta)
Después:  python actualizar_index.py   (incrusta los datos en index.html)
"""
import json, sys
sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
from textos import T as TEXTOS
P = ["PP", "PSOE", "VOX", "Frente Amplio", "ERC", "Junts", "PNV", "EH Bildu"]
SM = "Sin mención"

# (categoria, afirmacion, {partido: (valor, fuente)})
D = [
# ---------------- VIVIENDA ----------------
("Vivienda", "Limitar por ley el precio del alquiler en las zonas declaradas tensionadas.", {
 "PP": (-1, "p. 42, medida 145: derogar la Ley de Vivienda y eliminar las zonas tensionadas y el índice de precios"),
 "PSOE": (1, "p. 30, medida 62: congelar temporalmente las rentas que superen los índices de referencia en mercados tensionados"),
 "VOX": (-1, "p. 23, medida 30: derogación de la Ley de Vivienda (que contiene la limitación)"),
 "Frente Amplio": (1, "p. 13, apartado 1.3 'Bajar el precio de alquileres e hipotecas': tope de precios en todas las zonas tensionadas"),
 "ERC": (0, "p. 19, medida 55: pide competencias para una ley catalana de arrendamientos; no fija postura sobre el tope estatal"),
 "Junts": (-1, "p. 60, medida 2.2: derogar los artículos de la Ley 12/2023 de contención de precios y zonas tensionadas"),
 "PNV": (0, "p. 8, apartado 1.1: regular alquiler de temporada y turístico; sin mención a topes de precio"),
 "EH Bildu": (1, "p. 5, apartado 1.1 Vivienda: regulación del alquiler en zonas tensionadas y límite del 2% de actualización anual"),
}),
("Vivienda", "Desalojar las viviendas ocupadas ilegalmente en un plazo máximo de 48 horas.", {
 "PP": (1, "p. 43, medida 157: 'el ocupa saldrá en 48 horas por orden judicial'"),
 "PSOE": (1, "p. 100, apartado Justicia: desalojo de viviendas ocupadas en 48 horas (y p. 101, medida 438)"),
 "VOX": (1, "p. 24, medida 31: desalojo en menos de 24 horas"),
 "Junts": (1, "p. 17, objetivo 1, medida 1.1: desalojar ocupaciones ilegales en un máximo de 48 horas"),
}),
("Vivienda", "Prohibir la compra de viviendas por parte de fondos de inversión, entidades financieras y otras personas jurídicas con ánimo de lucro.", {
 "PSOE": (0, "p. 32, medida 78: limitar la compra especulativa solo en zonas tensionadas; p. 31, medida 70: impuesto a fondos (no prohibición)"),
 "VOX": (0, "p. 25, medida 35: fiscalidad agravada para fondos y compradores no comunitarios (no prohibición)"),
 "Frente Amplio": (1, "p. 11, apartado 1.2: prohibición de compra especulativa a personas jurídicas y bancos"),
 "ERC": (0, "p. 20, medida 63: limitaciones y obligaciones fiscales a fondos y grandes tenedores (no prohibición)"),
 "Junts": (1, "p. 17, objetivo 4, medida 4.1: prohibir hasta 2028 la compra de viviendas por entidades financieras y fondos de inversión"),
 "PNV": (0, "p. 8, apartado 1.1, punto 05: reducir prácticas especulativas, sin concretar"),
 "EH Bildu": (1, "p. 5, apartado 1.1: prohibición de la compra especulativa por entidades con ánimo de lucro, fondos y grandes tenedores"),
}),
("Vivienda", "Reducir el IVA en la compra de la primera vivienda habitual.", {
 "PP": (1, "p. 43, medida 153: IVA del 10% al 4% para menores de 40 años"),
 "VOX": (1, "p. 24, medida 34: IVA del 0% para la primera vivienda habitual de nueva construcción"),
 "Frente Amplio": (0, "p. 18: propone exención del ITP (no del IVA) para la primera vivienda habitual"),
 "ERC": (1, "p. 19, medida 59, titulada 'Incrementar els tipus de l'IVA i l'ITP': 'cal que es redueixin els tipus impositius quan l'ús final de l'habitatge sigui la primera residència' (se refiere a ambos impuestos)"),
 "Junts": (1, "p. 17, objetivo 3, medida 3.4: IVA de vivienda nueva del 10% al 5% para residencia habitual"),
}),
("Vivienda", "Aplicar el tipo general de IVA (21%) a los alojamientos turísticos de corta duración.", {
 "PSOE": (0, "p. 32, medida 73: habilitar a los municipios para gravar las pernoctaciones; sin mención al IVA"),
 "Frente Amplio": (1, "p. 12, apartado 1.2: los pisos turísticos tributarán al tipo general del IVA del 21%"),
 "ERC": (1, "p. 19, medida 60: elevar al 21% el IVA del alquiler turístico"),
 "EH Bildu": (1, "p. 6, apartado 1.1 (y p. 14): IVA del 21% para alojamientos turísticos de corta duración"),
}),
# ---------------- PENSIONES ----------------
("Pensiones y Mayores", "Revalorizar anualmente las pensiones conforme al IPC.", {
 "PP": (1, "p. 34, medida 108: las pensiones subirán cada año con el IPC"),
 "PSOE": (1, "p. 40, medida 100 (y p. 89, medida 365): blindar constitucionalmente la revalorización conforme al IPC"),
 "VOX": (0, "p. 10, medida 7: sostenibilidad del sistema vía crecimiento; sin mención al IPC"),
 "Frente Amplio": (1, "p. 64, apartado 4.3: revalorización automática con arreglo al IPC en la Constitución"),
 "ERC": (1, "p. 26, medida 107: revalorizar según el IPC de cada territorio"),
 "Junts": (1, "p. 57, medida 5.1: revisión anual según el IPC catalán"),
 "PNV": (1, "p. 31, apartado 4.1, punto 01: revalorizar anualmente conforme al IPC"),
 "EH Bildu": (1, "p. 7, apartado 1.3: mantener y blindar la revalorización anual al IPC"),
}),
("Pensiones y Mayores", "Eliminar las penalizaciones por jubilación anticipada a quienes hayan cotizado 40 años o más.", {
 "PSOE": (0, "p. 40, medida 103: evaluar la reducción de penalizaciones en jubilación anticipada involuntaria con largas carreras"),
 "Frente Amplio": (1, "p. 65, apartado 4.3: eliminar la penalización a quienes han cotizado más de 40 años"),
 "ERC": (0, "p. 26, medida 110: jubilación anticipada sin penalización solo en profesiones penosas o peligrosas"),
 "Junts": (1, "p. 58 y p. 70, medida 5.4: eliminar con carácter retroactivo las penalizaciones con 40 años o más cotizados"),
 "PNV": (1, "p. 31, apartado 4.1, punto 03: eliminar penalizaciones con más de 40 años cotizados"),
 "EH Bildu": (1, "p. 8, apartado 1.3: derecho a pensión sin penalización con al menos 40 años de cotización"),
}),
("Pensiones y Mayores", "Elevar las pensiones mínimas hasta al menos el nivel del salario mínimo interprofesional.", {
 "PSOE": (0, "p. 39: convergencia de las pensiones mínimas con estándares de ingresos, sin fijar el SMI"),
 "Frente Amplio": (1, "p. 64, apartado 4.3: ninguna pensión inferior al SMI"),
 "Junts": (1, "p. 57, medida 5.1: igualar pensiones mínimas y de viudedad al salario mínimo catalán (1.400 €)"),
 "PNV": (0, "p. 31, punto 02: mejorar progresivamente las pensiones mínimas, sin fijar referencia"),
 "EH Bildu": (1, "p. 8, apartado 1.3: pensiones mínimas de al menos 1.220 €, 'estableciendo la cuantía y su actualización acorde al SMI' (el SMI vigente es de 1.221 €, según el programa del PSOE, p. 35)"),
}),
("Pensiones y Mayores", "Fomentar los planes de pensiones complementarios de empresa y la previsión social complementaria.", {
 "PSOE": (0, "p. 42: reserva las mutualidades a la previsión social complementaria; sin medida de fomento"),
 "Frente Amplio": (0, "p. 53: elimina deducciones por planes privados individuales; no se pronuncia sobre los de empresa"),
 "Junts": (1, "p. 57, medida 5.1: fomentar planes de pensiones complementarios o de empresa"),
 "PNV": (1, "p. 31, punto 08: extender los sistemas de previsión social de empleo vía negociación colectiva"),
}),
("Pensiones y Mayores", "Rebajar la edad ordinaria de jubilación a los 65 años.", {
 "Frente Amplio": (1, "p. 65, apartado 4.3: devolver la edad de jubilación a los 65 años"),
 "EH Bildu": (0, "p. 7, apartado 1.3: rechaza aumentar la edad de jubilación, sin proponer rebajarla"),
}),
("Pensiones y Mayores", "Incentivar con deducciones en el IRPF la jubilación activa (compatibilizar pensión y trabajo).", {
 "PP": (1, "p. 34, medida 108: incentivar la jubilación activa mediante deducciones en el IRPF"),
}),
# ---------------- EMPLEO ----------------
("Empleo y Salarios", "Fijar por ley el salario mínimo interprofesional en al menos el 60% del salario medio.", {
 "PSOE": (1, "p. 37, medida 87: blindar por ley el SMI por encima del 60% del salario medio"),
 "Frente Amplio": (1, "p. 58, apartado 4.1: suelo legal del SMI al 60% del salario medio neto"),
 "ERC": (1, "p. 20, medida 66: SMI estatal al 60% del salario medio bruto"),
 "Junts": (0, "p. 70, medida 5.1: el objetivo del 60% se refiere a un salario mínimo catalán"),
}),
("Empleo y Salarios", "Permitir que las comunidades autónomas establezcan un salario mínimo propio superior al estatal.", {
 "ERC": (1, "p. 20, medida 67: salario mínimo catalán de 1.460 €"),
 "Junts": (1, "p. 68 (competencias) y p. 70, medida 5.1: salario mínimo catalán"),
 "PNV": (1, "p. 9, apartado 1.3, punto 01: competencia plena para un salario mínimo propio"),
 "EH Bildu": (1, "p. 6, apartado 1.2: modificar el Estatuto de los Trabajadores para que las CCAA fijen su propio SMI"),
}),
("Empleo y Salarios", "Reducir la jornada laboral máxima legal a 37,5 horas semanales sin reducción salarial.", {
 "PSOE": (1, "p. 41, medida 108: completar la reducción de jornada a 37,5 horas"),
 "Frente Amplio": (1, "p. 7 y p. 62: 37,5 horas de forma inmediata, hacia 32 horas"),
 "ERC": (1, "p. 26, medida 105: jornada máxima de 37,5 horas sin reducción salarial"),
 "Junts": (0, "Sin propuesta programática (solo aparece en el balance de legislatura, p. 88, que no se usa como fuente)", "solo en balance, sin propuesta"),
 "EH Bildu": (1, "p. 6, apartado 1.2: reducción hasta 32 horas o semana de 4 días sin reducción salarial"),
}),
("Empleo y Salarios", "Reformar el despido improcedente para que la indemnización repare el daño real y tenga carácter disuasorio.", {
 "PSOE": (1, "p. 41, medida 110: reparación efectiva, proporcionada y disuasoria"),
 "Frente Amplio": (1, "p. 60, 'Despido reparador y disuasorio'"),
 "ERC": (1, "p. 26, apartado E 'Treball digne': recuperar 45 días por año trabajado con un máximo de 42 mensualidades"),
 "EH Bildu": (1, "p. 6, apartado 1.2: indemnización por despido improcedente de al menos 45 días"),
}),
("Empleo y Salarios", "Implantar un registro horario digital obligatorio accesible a la Inspección de Trabajo.", {
 "PSOE": (1, "p. 41, medida 109: registro horario digital fiable"),
 "ERC": (1, "p. 26, medida 105: reforzar el registro diario de jornada"),
 "EH Bildu": (1, "p. 6, apartado 1.2: registro horario digital obligatorio accesible a la Inspección"),
}),
("Empleo y Salarios", "Reforzar el papel de las mutuas en la gestión de las bajas por incapacidad temporal para reducir el absentismo.", {
 "PP": (1, "p. 46, medida 175: reforzar el papel de las mutuas para agilizar la incapacidad temporal y atajar el absentismo"),
 "PSOE": (-1, "p. 41, medida 107: convertir las mutuas en entidades gestoras públicas reforzando el control público (dirección opuesta)"),
 "Frente Amplio": (-1, "p. 30: el control de altas y bajas corresponderá en exclusiva a los médicos del SNS, limitando a las mutuas"),
 "Junts": (0, "p. 70, medida 5.7: plan contra el absentismo, sin mencionar a las mutuas"),
 "PNV": (0, "p. 10, punto 11: analizar el absentismo y proponer medidas de control, sin mencionar a las mutuas"),
}),
# ---------------- AUTÓNOMOS ----------------
("Autónomos y Pymes", "Eximir de declarar y cobrar el IVA a los autónomos y pequeñas empresas que facturen menos de 85.000 euros anuales.", {
 "PP": (1, "p. 46, medida 171"),
 "Frente Amplio": (1, "p. 99, apartado 8.1: IVA franquiciado por debajo de 85.000 €"),
 "Junts": (1, "p. 69, medida 2.8: IVA franquiciado voluntario hasta 85.000 €"),
}),
("Autónomos y Pymes", "Mantener una cuota de autónomos nula o reducida mientras los ingresos no superen el salario mínimo.", {
 "PP": (0, "p. 46, medida 170: cuota cero el primer año y el segundo si no se alcanza el SMI; a partir del tercer año no se vincula al SMI, por eso es parcial"),
 "VOX": (1, "p. 9, medida 2: cuota de 0 € por debajo del SMI y progresiva desde 50 € por encima"),
 "Frente Amplio": (1, "p. 99, apartado 8.1: mantener la tarifa plana de 88 € mientras los ingresos sean inferiores al SMI"),
}),
("Autónomos y Pymes", "Eximir de la cuota a la Seguridad Social a los nuevos autónomos durante su primer año (o primeros años) de actividad.", {
 "PP": (1, "p. 46, medida 170: sin cuota durante el primer año"),
 "Junts": (1, "p. 61, medida 4.3: cuota cero para jóvenes de hasta 35 años durante 3 años"),
}),
("Autónomos y Pymes", "Ingresar el IVA a Hacienda solo cuando se cobren las facturas.", {
 "Frente Amplio": (1, "p. 99, apartado 8.1: plena efectividad del IVA de caja"),
 "Junts": (1, "p. 69, medida 3.4: para autónomos y empresas con facturación inferior a 2 millones"),
}),
("Autónomos y Pymes", "Establecer mecanismos efectivos, incluido un régimen sancionador, para hacer cumplir los plazos legales de pago a pymes y autónomos.", {
 "Frente Amplio": (1, "p. 99, apartado 8.1: régimen sancionador para la ley de morosidad"),
 "ERC": (1, "p. 23, medida 86: 'establir mecanismes efectius per garantir el compliment dels terminis legals de pagament'"),
 "Junts": (1, "p. 69, medida 3.8: régimen de control y sanciones contra la morosidad pública y privada"),
}),
("Autónomos y Pymes", "Proteger la vivienda habitual del autónomo frente a las deudas derivadas de su actividad.", {
 "PP": (1, "p. 46, medida 170: protegida por defecto"),
 "Junts": (1, "p. 69, medida 3.5"),
}),
# ---------------- IMPUESTOS ----------------
("Grandes Empresas e Impuestos", "Convertir en permanentes los impuestos sobre la banca y las grandes empresas energéticas.", {
 "PSOE": (0, "Sin propuesta programática (solo citado como logro en el balance, p. 36)", "solo en balance, sin propuesta"),
 "Frente Amplio": (1, "p. 51, apartado 3.1: recuperar con carácter estructural el gravamen del 1,2% a banca y energéticas"),
 "ERC": (1, "p. 22, medidas 75 y 76: recuperar el impuesto a energéticas y hacer permanente el de la banca"),
 "Junts": (0, "Sin propuesta programática (solo aparece en el balance de legislatura, p. 88, que no se usa como fuente)", "solo en balance, sin propuesta"),
 "EH Bildu": (1, "p. 14: impuesto permanente a las energéticas y más peso del impuesto a la banca"),
}),
("Grandes Empresas e Impuestos", "Establecer un tipo mínimo efectivo en el Impuesto sobre Sociedades para los grandes grupos empresariales.", {
 "PSOE": (0, "p. 107, medida 458: apoyo a la tributación mínima de multinacionales en el marco OCDE/ONU, no un tipo mínimo propio en Sociedades"),
 "Frente Amplio": (1, "p. 51, apartado 3.1: tipo mínimo efectivo del 20%"),
 "ERC": (0, "p. 27: reforzar la progresividad de Sociedades según dimensión, sin tipo mínimo"),
}),
("Grandes Empresas e Impuestos", "Mantener y reforzar el impuesto sobre las grandes fortunas.", {
 "PSOE": (1, "p. 48 ('más impuestos a los ultrarricos') y p. 107, medida 457: impuesto mínimo global a las grandes fortunas"),
 "Frente Amplio": (1, "p. 52, apartado 3.2: rebajar a 1 millón el umbral y un tipo mínimo del 2%"),
 "ERC": (1, "p. 22, medida 74: hacer permanente el impuesto de solidaridad y subir tipos"),
 "EH Bildu": (1, "p. 14: aumentar el peso del impuesto a las grandes fortunas"),
}),
("Grandes Empresas e Impuestos", "Suprimir el Impuesto sobre Sucesiones y Donaciones.", {
 "Frente Amplio": (-1, "p. 52-53, apartado 3.2: nuevo impuesto estatal sobre grandes herencias, complementario al de Sucesiones"),
 "Junts": (1, "p. 58, medida 5.4: impulsar la eliminación del impuesto de sucesiones"),
}),
("Grandes Empresas e Impuestos", "Deflactar anualmente la tarifa del IRPF conforme a la inflación.", {
 "PP": (1, "p. 47, medida 178"),
 "Junts": (1, "p. 57, medida 5.2 y p. 68, medida 2.1"),
}),
("Grandes Empresas e Impuestos", "Reducir el IVA de los alimentos básicos.", {
 "PP": (1, "p. 47, medida 180: IVA del 0% mientras dure la crisis de inflación"),
 "PSOE": (0, "p. 38, medida 94: vigilar que cualquier rebaja llegue al precio final, sin proponerla"),
 "VOX": (1, "p. 9, medida 2: rebaja del IVA de productos esenciales y de primera necesidad"),
 "Frente Amplio": (1, "p. 8: reducir el IVA de los bienes básicos"),
 "ERC": (1, "p. 21, medida 70: rebajar el IVA de alimentos básicos e higiene"),
 "PNV": (1, "p. 21, apartado 2.7, punto 01: reforma del IVA estudiando tipos cero o superreducidos para alimentos básicos"),
}),
# ---------------- SANIDAD Y EDUCACIÓN ----------------
("Sanidad y Educación", "Establecer la gestión pública directa como modalidad preferente en la sanidad, limitando la gestión privada.", {
 "PSOE": (1, "p. 49, medida 138: gestión directa como modalidad preferente"),
 "VOX": (-1, "p. 37, medida 62: fomento de la colaboración público-privada para reducir listas de espera"),
 "Frente Amplio": (1, "p. 26: derogar la Ley 15/1997; gestión directa como vía general"),
 "ERC": (1, "p. 41: modelo sanitario con gestión pública y freno a la privatización"),
 "EH Bildu": (1, "p. 11: derogar la Ley 15/1997 de nuevas formas de gestión"),
}),
("Sanidad y Educación", "Incluir la atención bucodental en la cartera de servicios de la sanidad pública.", {
 "PSOE": (1, "p. 49, medida 137: Plan Sonríe"),
 "Frente Amplio": (1, "p. 27: ampliación de la cobertura bucodental"),
 "EH Bildu": (1, "p. 10: ampliar la cartera común con la salud bucodental"),
}),
("Sanidad y Educación", "Derogar o sustituir la LOMLOE por un nuevo marco educativo.", {
 "PP": (1, "p. 51, medida 209: nuevo marco educativo que sustituya a la LOMLOE"),
 "VOX": (1, "p. 41, medida 69: derogación de la LOMLOE"),
}),
("Sanidad y Educación", "Garantizar la libre elección de centro educativo y mantener los conciertos educativos donde haya demanda.", {
 "PP": (1, "p. 51, medida 212"),
 "VOX": (1, "p. 41, medida 67 y p. 42, medida 74: libre elección de centro y distrito único"),
 "Frente Amplio": (-1, "p. 31: hoja de ruta para que el 100% de los fondos públicos vayan a la educación pública"),
 "Junts": (0, "p. 9 y p. 53-54: defiende la red concertada, pero no propone libre elección de centro ni distrito único"),
}),
("Sanidad y Educación", "Garantizar el derecho a recibir la enseñanza en castellano en todas las etapas educativas y en todo el territorio.", {
 "PP": (1, "p. 32, medida 96"),
 "VOX": (1, "p. 41, medida 66"),
 "Frente Amplio": (-1, "p. 32: garantizar la inmersión lingüística en catalán como lengua vehicular en Cataluña"),
 "ERC": (-1, "p. 10: el catalán como lengua vehicular y la inmersión como pilares del modelo educativo"),
 "Junts": (-1, "p. 8-9: la escuela catalana con el catalán como lengua vehicular es una 'línea roja'"),
}),
("Sanidad y Educación", "Universalizar la educación infantil gratuita de 0 a 3 años.", {
 "PP": (1, "p. 44, medida 163: Estado y CCAA financiarán a medias cada plaza 0-3 para que sea gratuita al final de la legislatura"),
 "PSOE": (1, "p. 51, medida 157"),
 "VOX": (1, "p. 51: gratuidad real de la educación infantil de 0 a 3 años"),
 "Frente Amplio": (1, "p. 25: universalización de la educación de 0 a 3 años"),
 "ERC": (1, "p. 11, medida 20: financiación estatal de la educación pública y gratuita de 0 a 3 años"),
 "Junts": (1, "p. 54, medida 1.3: financiación pública estatal de la etapa 0-3"),
}),
# ---------------- TERRITORIAL Y ENERGÍA ----------------
("Modelo Territorial y Energía", "Negociar con el Estado la convocatoria de un referéndum de autodeterminación.", {
 "PP": (0, "p. 15, medida 17: defensa de la unidad de España, sin mención expresa al referéndum"),
 "VOX": (0, "p. 55-56, medida 103: ilegalizar organizaciones que atenten contra la integridad territorial, sin mención expresa al referéndum"),
 "Frente Amplio": (0, "p. 8: República federal y plurinacional, sin mención al referéndum"),
 "ERC": (1, "p. 8, medida 1: negociar un referéndum de autodeterminación en Cataluña"),
 "Junts": (1, "p. 8 y p. 12: derecho a la autodeterminación y referéndum acordado"),
 "EH Bildu": (0, "p. 24, apartado 2.1: reconoce el derecho a decidir del pueblo vasco, pero no propone negociar un referéndum"),
}),
("Modelo Territorial y Energía", "Recuperar el delito de sedición en el Código Penal.", {
 "PP": (1, "p. 15, medida 17"),
 "VOX": (1, "p. 55, medida 103"),
}),
("Modelo Territorial y Energía", "Implantar un concierto económico para Cataluña por el que la Generalitat recaude todos los impuestos generados en su territorio.", {
 "PP": (-1, "p. 33, medida 100: financiación multilateral, 'ningún privilegio a cambio de apoyo político'"),
 "PSOE": (0, "p. 60, medida 229: impulsar el nuevo sistema general de financiación autonómica"),
 "ERC": (1, "p. 11-12: concierto económico solidario / financiación singular basada en ingresos"),
 "Junts": (1, "p. 10 y p. 68, objetivo 1: concierto económico con la Agencia Tributaria de Cataluña"),
}),
("Modelo Territorial y Energía", "Condonar o asumir por el Estado parte de la deuda autonómica (incluida la del FLA).", {
 "PP": (-1, "p. 33, medida 102: 'cada comunidad autónoma responderá de su deuda'"),
 "PSOE": (1, "p. 61, medida 231: asunción parcial de 83.000 millones de deuda autonómica"),
 "Frente Amplio": (1, "p. 111, apartado 11.2: condonación condicionada a no hacer dumping fiscal"),
 "ERC": (1, "p. 12: quita de la deuda del FLA"),
 "Junts": (1, "p. 68, medida 1.3: condonación del 100% de la deuda con el FLA"),
}),
("Modelo Territorial y Energía", "Transferir a las comunidades autónomas la gestión del régimen económico de la Seguridad Social.", {
 "PP": (-1, "p. 15, medida 18: blindar legalmente la caja única de la Seguridad Social"),
 "Junts": (1, "p. 56: reclama la gestión de la Seguridad Social"),
 "EH Bildu": (1, "p. 8, apartado 1.3: transferencia del Régimen Económico de la Seguridad Social a las instituciones vascas y navarras"),
}),
("Modelo Territorial y Energía", "Impulsar la oficialidad del catalán, el euskera y el gallego en la Unión Europea.", {
 "PSOE": (1, "p. 111, medida 485"),
 "ERC": (1, "p. 9 y p. 16"),
 "Junts": (1, "p. 19, apartado de lengua: competencia 4"),
 "PNV": (1, "p. 41, punto 04"),
 "EH Bildu": (1, "p. 25"),
}),
("Modelo Territorial y Energía", "Prolongar la vida útil de las centrales nucleares y revisar su calendario de cierre.", {
 "PP": (1, "p. 54: tramitar la extensión de su vida útil en los cien primeros días"),
 "PSOE": (-1, "p. 66, medida 240: mantener el calendario de cierre hasta 2035"),
 "VOX": (1, "p. 12, medida 8: derogar el calendario de cierre"),
 "Frente Amplio": (-1, "p. 71: cumplir el calendario de cierre (Almaraz en 2027-2028)"),
 "ERC": (0, "p. 31, medida 147: solo pide la aportación estatal al Fondo de Transición Nuclear"),
 "Junts": (1, "p. 78, medida 5.1: revisar el calendario de cierre de las nucleares catalanas para garantizar el suministro"),
 "EH Bildu": (-1, "p. 15: mantener el calendario de cierre del PNIEC"),
}),
("Modelo Territorial y Energía", "Reducir los impuestos (incluido el IVA) sobre el consumo de electricidad.", {
 "VOX": (1, "p. 11, medida 8: bajada masiva de los impuestos de la energía eléctrica"),
 "Frente Amplio": (1, "p. 54: IVA progresivo de la luz con tipo reducido para los consumos vitales"),
 "Junts": (1, "p. 69, medida 2.9: IVA de la luz y el gas natural al 10%"),
 "PNV": (1, "p. 16, punto 06: Impuesto Especial sobre la Electricidad al 0,5%; p. 21, punto 01: revisar la tributación de la electricidad"),
 "EH Bildu": (0, "p. 18: revisar la fiscalidad para no penalizar la electricidad frente a los combustibles fósiles"),
}),
]

N = [
("Vivienda", "Regular los alquileres de temporada para impedir que se utilicen para eludir las garantías del alquiler de vivienda habitual.", {
 "PSOE": (0, "Sin propuesta programática (solo citado como logro en el balance, p. 26)", "solo en balance, sin propuesta"),
 "Frente Amplio": (1, "p. 12, apartado 1.2: extinción de los alquileres de temporada fraudulentos en zonas tensionadas"),
 "ERC": (0, "p. 19, medida 59: subir el IVA y el ITP del alquiler de temporada (medida fiscal, no regulatoria)"),
 "PNV": (1, "p. 8, apartado 1.1, puntos 03 y 04: evitar el uso fraudulento de los contratos de temporada y regularlos"),
}),
("Vivienda", "Conceder avales públicos para que los jóvenes puedan financiar la entrada de la compra de su primera vivienda.", {
 "PP": (1, "p. 43, medida 154: aval público de hasta el 20% del valor de la vivienda para menores de 40 años"),
 "PSOE": (0, "p. 31, medida 67: préstamos de hasta 50.000 € sin intereses (programa TUCASA), no avales"),
 "VOX": (0, "p. 23, medida 29: avales a la financiación de la promoción de vivienda protegida, no al comprador"),
 "Junts": (1, "p. 16, apartado de vivienda: avales públicos para acceder a la primera vivienda"),
}),
("Pensiones y Mayores", "Aumentar la financiación estatal del sistema de atención a la dependencia.", {
 "PP": (1, "p. 35, medida 114: financiación estable y aportación estatal efectiva del 50% del coste público"),
 "PSOE": (1, "p. 57, medida 206: financiación suficiente y estable del Servicio de Ayuda a Domicilio de la dependencia"),
 "VOX": (1, "p. 52, medida 95: reforzar el presupuesto en dependencia y las plazas en residencias"),
 "Frente Amplio": (1, "p. 23, apartado 2.2: despliegue presupuestario del Sistema de Atención a la Dependencia"),
 "ERC": (1, "p. 41, medida 201: garantizar la financiación de la Ley de Dependencia"),
 "Junts": (1, "p. 39, medida 1.1: que el Estado financie el 50% del gasto público en dependencia"),
 "PNV": (0, "p. 33, apartado 4.3: reforzar los servicios de apoyo a cuidadores, sin concretar la financiación estatal"),
 "EH Bildu": (0, "p. 12: avanzar hacia el derecho subjetivo a los cuidados, sin concretar la financiación estatal"),
}),
("Empleo y Salarios", "Derogar la reforma laboral aprobada en la última legislatura.", {
 "PSOE": (0, "Sin propuesta programática (la reforma laboral solo se defiende en el balance, p. 36)", "solo en balance, sin propuesta"),
 "VOX": (1, "p. 13, medida 8: derogar la legislación laboral del actual Gobierno"),
 "ERC": (0, "p. 26: pide revertir las reformas laborales de 2010 y 2012, no la vigente"),
}),
("Autónomos y Pymes", "Ampliar y facilitar el acceso de los autónomos a la prestación por cese de actividad.", {
 "PP": (1, "p. 46, medida 172: ampliar los supuestos y eliminar la burocracia que la deniega"),
 "PSOE": (1, "p. 42, compromisos de trabajo autónomo (medida previa a la 117): simplificar el acceso a la prestación por cese de actividad"),
 "Frente Amplio": (1, "p. 60: ampliar la cobertura por cese de actividad para carreras discontinuas"),
 "ERC": (0, "p. 13, medida 30: solo para los autónomos de la cultura"),
 "Junts": (1, "p. 69, medida 3.2: equiparar la protección de los autónomos ante el cese de actividad a la de los asalariados"),
 "PNV": (1, "p. 15, apartado 2.2, punto 04: aproximarla progresivamente a la prestación por desempleo"),
}),
("Autónomos y Pymes", "Facilitar que las plantillas se hagan cargo de empresas viables en cierre, venta o crisis, transformándolas en cooperativas o sociedades laborales.", {
 "PP": (0, "p. 46, medida 176: apoyo genérico a cooperativas y sociedades laborales, sin esta medida"),
 "Frente Amplio": (1, "p. 58 y p. 101: derecho preferente de adquisición de las plantillas con financiación pública"),
 "PNV": (1, "p. 15, apartado 2.2, punto 07: usando la capitalización de la prestación por desempleo"),
 "EH Bildu": (1, "p. 16: recuperación de empresas en crisis mediante fórmulas de propiedad colectiva"),
}),
("Grandes Empresas e Impuestos", "Aumentar la tributación en el IRPF de las rentas del capital más elevadas.", {
 "PSOE": (1, "p. 48, medida 130: tipo máximo del 35% para rentas del capital superiores a 300.000 €"),
 "Frente Amplio": (1, "p. 53, apartado 3.3 'Que las rentas del capital tributen como las del trabajo'"),
 "ERC": (1, "p. 20, apartado B: reforma del IRPF que penalice las rentas más altas dependientes del capital"),
}),
("Sanidad y Educación", "Valorar el conocimiento de la lengua cooficial en el acceso a la formación sanitaria especializada en las comunidades con más de una lengua oficial.", {
 "PP": (0, "p. 32, medida 97: los requisitos lingüísticos respetarán los derechos fundamentales (sin postura concreta en sanidad)"),
 "VOX": (0, "p. 37, medida 60: el desconocimiento de las lenguas regionales no será impedimento en las oposiciones a plazas sanitarias (se refiere a empleo, no a formación especializada)"),
 "Junts": (0, "p. 12 y p. 31: defiende el requisito lingüístico en la función pública en general, sin referirse a la formación sanitaria"),
 "PNV": (1, "p. 32, punto 02: valorar las lenguas oficiales en el acceso a la formación sanitaria especializada"),
}),
]
N2 = [
# ---------------- INMIGRACIÓN ----------------
("Inmigración", "Prohibir por ley las regularizaciones extraordinarias y masivas de inmigrantes en situación irregular.", {
 "PP": (1, "p. 19, medida 42"),
 "VOX": (1, "p. 15, medida 9: prohibición de las regularizaciones masivas"),
 "Frente Amplio": (-1, "p. 133, apartado 16.2: culminar la regularización de 2026 y crear un procedimiento estable de regularización"),
 "Junts": (1, "p. 48, objetivo 2, medida 2.2: oponerse a las regularizaciones masivas aprobadas por decreto"),
 "PNV": (0, "p. 25, punto 09: avanzar en los procesos de regularización previstos en la legislación"),
 "EH Bildu": (-1, "p. 20, apartado 1.11: garantizar una regularización efectiva, accesible y estable"),
}),
("Inmigración", "Establecer en la Ley de Extranjería un procedimiento permanente y reglado de regularización administrativa.", {
 "PP": (-1, "p. 19, medida 42: el arraigo será un reconocimiento individual excepcional, no una vía generalizada"),
 "VOX": (-1, "p. 15, medidas 9 y 11: quien entre ilegalmente nunca podrá regularizarse; supresión del arraigo"),
 "Frente Amplio": (1, "p. 133, apartado 16.2: procedimiento estable, permanente y reglado de regularización"),
 "Junts": (0, "p. 48, medida 2.3: criterios de arraigo exigentes con conocimiento del catalán (no se pronuncia sobre un procedimiento permanente)"),
 "EH Bildu": (1, "p. 20, apartado 1.11: regularización estable y nueva Ley de Extranjería"),
}),
("Inmigración", "Transferir a las comunidades autónomas las competencias de inmigración, incluidos los permisos de residencia y trabajo y las expulsiones.", {
 "PP": (-1, "p. 18, medida 35: una autoridad estatal única dirigirá toda la política migratoria"),
 "ERC": (1, "p. 14, medida 35: traspaso integral de las competencias en migración y asilo"),
 "Junts": (1, "p. 48, objetivo 1, medidas 1.1 a 1.3: competencias plenas, incluidos permisos, sanciones, expulsiones y CIE"),
 "PNV": (1, "p. 24, apartado 3.2, puntos 01 y 03: gestión integral de la migración y competencias de extranjería para la Ertzaintza"),
 "EH Bildu": (1, "p. 20, apartado 1.11: transferencia integral de las competencias migratorias"),
}),
("Inmigración", "Priorizar la contratación en origen de trabajadores extranjeros según las necesidades del mercado laboral.", {
 "PP": (1, "p. 19, medidas 40 y 41: contratos en origen y cupos anuales por sectores"),
 "PSOE": (1, "p. 92: impulsar la contratación en origen y simplificar los trámites"),
 "VOX": (-1, "p. 15, medida 9: España no puede acoger a más inmigrantes"),
 "Junts": (1, "p. 48, medida 2.1: vías legales y contratación en origen con planificación anual"),
 "PNV": (1, "p. 25, punto 08: contratación en origen ligada al mercado laboral vasco"),
}),
("Inmigración", "Cerrar los Centros de Internamiento de Extranjeros (CIE).", {
 "PP": (-1, "p. 19, medida 45: ampliar el tiempo máximo de permanencia en los centros de internamiento"),
 "Frente Amplio": (1, "p. 134: cierre de los CIE"),
 "Junts": (0, "p. 48, medida 1.3: pide la gestión de los CIE para la Generalitat, sin plantear su cierre"),
 "PNV": (0, "p. 28: promover alternativas a la privación de libertad en los CIE"),
 "EH Bildu": (1, "p. 20, apartado 1.11: rechazo a los CIE"),
}),
("Inmigración", "Dar acceso preferente a los españoles a la vivienda pública, las ayudas y los servicios sociales.", {
 "VOX": (1, "p. 19, medida 18: principio de prioridad nacional"),
}),
("Inmigración", "Exigir el aprendizaje de la lengua oficial como requisito para renovar el permiso de residencia.", {
 "PP": (1, "p. 19, medida 43: compromiso de integración con aprendizaje obligatorio del español"),
 "Junts": (1, "p. 48, medida 4.1: exigir el conocimiento del catalán en el arraigo y en la renovación de permisos"),
 "PNV": (0, "p. 25, punto 13: favorecer el aprendizaje del euskera como herramienta de integración, sin exigirlo"),
}),
("Inmigración", "Prohibir el burka y el niqab en los espacios públicos.", {
 "PP": (1, "p. 19, medida 43"),
 "VOX": (1, "p. 42, medida 71"),
 "Junts": (1, "p. 48, medida 4.2"),
}),
# ---------------- SEGURIDAD Y DEFENSA ----------------
("Seguridad y Defensa", "Aumentar la inversión en Defensa.", {
 "PP": (1, "p. 21, medidas 52 y 53: ley de programación y financiación de la defensa y más efectivos"),
 "PSOE": (0, "p. 112: hacer más eficiente la inversión en defensa en el marco europeo, sin aumentarla"),
 "VOX": (1, "p. 47, medida 89"),
 "Frente Amplio": (-1, "p. 137, apartado 17.1: reducción del gasto militar y rechazo al objetivo de la OTAN"),
 "EH Bildu": (-1, "p. 28: rechazar el aumento del gasto en defensa que exige la OTAN"),
}),
("Seguridad y Defensa", "Derogar o sustituir la Ley Orgánica 4/2015 de Seguridad Ciudadana.", {
 "PSOE": (1, "p. 99, medida 431: nueva Ley de Seguridad Ciudadana que sustituya a la de 2015"),
 "Frente Amplio": (1, "p. 149, apartado 18.3: derogación completa"),
 "ERC": (1, "p. 8, medida 2"),
 "Junts": (1, "p. 14, medida 1.10"),
 "PNV": (0, "p. 27, apartado 3.5, punto 02: reformarla, eliminando restricciones desproporcionadas"),
 "EH Bildu": (1, "p. 22: acabar con la Ley Mordaza"),
}),
("Seguridad y Defensa", "Endurecer y agilizar la respuesta penal frente a la multirreincidencia.", {
 "PP": (1, "p. 16, medida 20"),
 "Junts": (1, "p. 15, medida 6.1: aplicación efectiva de la Ley Orgánica 1/2026 contra la multirreincidencia"),
 "PNV": (1, "p. 24, punto 05"),
}),
("Seguridad y Defensa", "Reconocer a la policía autonómica como policía integral con todas las competencias, incluidas las de seguridad ciudadana e investigación.", {
 "ERC": (1, "p. 14, medida 36: Mossos como policía integral sin excepciones"),
 "Junts": (1, "p. 21: reforma estatal para que los Mossos ejerzan plenamente como policía integral"),
 "PNV": (1, "p. 24, punto 01: Ertzaintza como policía integral"),
 "EH Bildu": (1, "p. 27: carácter integral de la Ertzaintza y de la Policía Foral"),
}),
("Seguridad y Defensa", "Reconocer como profesión de riesgo a la Policía Nacional y la Guardia Civil y completar su equiparación salarial.", {
 "PP": (1, "p. 17, medida 32"),
 "PSOE": (0, "p. 99, medida 429: estudiar la penosidad de cara a la jubilación, sin equiparación salarial"),
 "VOX": (1, "p. 46, medida 84"),
}),
("Seguridad y Defensa", "Aumentar los efectivos de la Policía Nacional y la Guardia Civil.", {
 "PP": (1, "p. 17, medida 32 y p. 18, medida 36: más plazas y refuerzo en fronteras"),
 "PSOE": (1, "p. 99, medida 425"),
 "VOX": (0, "p. 46, medida 84: más inversión, sin hablar de efectivos"),
}),
("Seguridad y Defensa", "Abandonar la OTAN.", {
 "PP": (-1, "p. 21: reforzar los contingentes españoles de la OTAN"),
 "Frente Amplio": (0, "p. 137: rechazo al objetivo de gasto de la OTAN y desmilitarización, sin plantear la salida"),
 "ERC": (0, "p. 16: Europa autónoma de la OTAN en defensa, sin plantear la salida"),
 "Junts": (-1, "p. 26: una Cataluña independiente miembro de la UE y de la OTAN"),
 "EH Bildu": (1, "p. 28, apartado 3.2.4: rechazo a la OTAN"),
}),
("Seguridad y Defensa", "Adherirse al Tratado sobre la Prohibición de las Armas Nucleares.", {
 "PSOE": (0, "p. 108, medida 465: participar como Estado observador, sin adherirse"),
 "Frente Amplio": (1, "p. 137: firma y ratificación del tratado"),
 "EH Bildu": (1, "p. 28, apartado 3.2.6"),
}),
# ---------------- REGENERACIÓN DEMOCRÁTICA ----------------
("Regeneración Democrática", "Que los jueces elijan directamente a los doce vocales judiciales del Consejo General del Poder Judicial.", {
 "PP": (1, "p. 27, medida 72"),
 "VOX": (1, "p. 55: voto personal, directo y secreto de los jueces"),
 "Frente Amplio": (-1, "p. 155: los vocales seguirán eligiéndose por tres quintos de las Cortes, con un mecanismo antibloqueo"),
 "Junts": (0, "p. 14: despolitizar el CGPJ, sin concretar el sistema de elección"),
}),
("Regeneración Democrática", "Derogar la Ley de Amnistía.", {
 "PP": (1, "p. 25, medida 60"),
 "Junts": (0, "Sin propuesta programática (solo se valora como logro, p. 7 y p. 10)", "solo en balance, sin propuesta"),
}),
("Regeneración Democrática", "Prohibir los indultos a condenados por corrupción.", {
 "PP": (1, "p. 25, medida 60: nueva Ley del Indulto que excluya la corrupción"),
 "VOX": (1, "p. 56, medida 103"),
}),
("Regeneración Democrática", "Derogar la Ley de Memoria Democrática.", {
 "PP": (1, "p. 37, medida 129: derogarla y aprobar una Ley de Concordia"),
 "PSOE": (-1, "p. 98, medidas 420 a 423: ampliar la reparación, la red de lugares de memoria y la Memoria Democrática en la educación"),
 "VOX": (1, "p. 30, medida 46: superar las leyes ideológicas como la de Memoria Democrática"),
 "Frente Amplio": (-1, "p. 153, apartado 18.6: implementar la Ley de Memoria Democrática"),
 "ERC": (-1, "p. 7-8: exigir al Estado que cumpla la Ley de Memoria Democrática"),
 "PNV": (-1, "p. 40, punto 06: aplicación íntegra de la legislación de Memoria Democrática"),
 "EH Bildu": (-1, "p. 27, apartado 3.1: ampliar la Ley de Memoria Democrática"),
}),
("Regeneración Democrática", "Limitar los aforamientos de los cargos públicos, eliminándolos para los delitos ajenos al ejercicio del cargo.", {
 "PP": (1, "p. 25, medida 61: corregir su extensión excesiva"),
 "PSOE": (1, "p. 90, medida 373"),
}),
("Regeneración Democrática", "Reforzar la independencia del Fiscal General del Estado respecto del Gobierno.", {
 "PP": (1, "p. 26, medida 70: mandato único de cinco años que no cesa con el Gobierno"),
 "PSOE": (1, "p. 100, medida 436: mandato de cinco años desvinculado de la legislatura y prohibición de instrucciones del Gobierno sobre casos concretos"),
 "VOX": (1, "p. 55: garantizar su imparcialidad e independencia"),
 "Junts": (1, "p. 14, medida 4.9: reformar la Fiscalía según parámetros europeos de independencia"),
}),
("Regeneración Democrática", "Sustituir la Ley de Secretos Oficiales de 1968 por una nueva ley con plazos de desclasificación.", {
 "PP": (1, "p. 29, medida 91"),
 "Frente Amplio": (1, "p. 153: reforma de la ley y desclasificación documental"),
 "Junts": (1, "p. 13, medida 1.9"),
 "PNV": (1, "p. 40, punto 01"),
 "EH Bildu": (1, "p. 27: derogar la Ley de Secretos Oficiales"),
}),
("Regeneración Democrática", "Suprimir del Código Penal los delitos de injurias a la Corona y de ultraje a los símbolos del Estado.", {
 "VOX": (-1, "p. 56, medida 105: agravar las penas por ofensas y ultrajes a España y sus símbolos, incluida la Corona"),
 "Frente Amplio": (1, "p. 149: derogar los delitos contra la Corona y de ultraje"),
 "ERC": (1, "p. 8, medida 3"),
 "Junts": (1, "p. 13: suprimir el delito de injurias"),
 "PNV": (0, "p. 27, punto 03: reformar estos delitos para adecuarlos a los estándares europeos, sin suprimirlos"),
 "EH Bildu": (1, "p. 22: despenalizar las críticas a la Corona y a las instituciones del Estado"),
}),
# ---------------- DIGITALIZACIÓN E IA ----------------
("Digitalización e IA", "Hacer obligatoria la verificación de edad y fijar una edad mínima para tener cuenta en redes sociales.", {
 "PP": (1, "p. 45, medida 168: ninguna cuenta antes de los 14 años y autorización parental hasta los 16"),
 "Frente Amplio": (1, "p. 41: regulación de las plataformas dirigidas a menores de 16 años sin verificación de edad"),
 "ERC": (0, "p. 35, medida 171: diseños adecuados a la edad, sin edad mínima ni verificación obligatoria"),
 "Junts": (0, "p. 80: prevención de los diseños adictivos para menores, sin edad mínima"),
 "PNV": (1, "p. 35, punto 05: mecanismos proporcionados de verificación de edad"),
}),
("Digitalización e IA", "Condicionar la autorización de centros de datos a criterios de consumo de energía y agua.", {
 "PP": (0, "p. 54: anticipar la capacidad eléctrica para los centros de datos, sin condiciones"),
 "PSOE": (1, "p. 69, medida 266: renovables, reutilización del calor y uso responsable del agua"),
 "Frente Amplio": (1, "p. 81: canon sobre el agua y prohibición de refrigerar con agua en cuencas con sequía"),
 "Junts": (1, "p. 80, medida 4.1: condicionar sus autorizaciones"),
 "EH Bildu": (1, "p. 16 y p. 21: sostenibilidad energética y territorial"),
}),
("Digitalización e IA", "Garantizar por ley la atención presencial en las oficinas de la Administración sin necesidad de cita previa.", {
 "PP": (1, "p. 14, medida 9: la cita previa servirá para organizar la atención, no para impedirla"),
 "PSOE": (1, "p. 101: atención por un empleado público sin cita previa"),
 "VOX": (1, "p. 27, medida 39: fin de la cita previa"),
 "Frente Amplio": (1, "p. 22: atención presencial obligatoria"),
 "Junts": (1, "p. 30, medida 3.3: Ley de Garantía de Atención Presencial Directa"),
 "EH Bildu": (1, "p. 12: canales presenciales obligatorios mientras exista brecha digital"),
}),
("Digitalización e IA", "Garantizar la revisión humana de las decisiones automatizadas o tomadas con IA que afecten a los derechos de las personas.", {
 "PP": (1, "p. 14: supervisión humana en toda decisión de la Administración que afecte a derechos"),
 "PSOE": (1, "p. 95: ninguna decisión que nos afecte se tomará solo de forma automatizada"),
 "Frente Amplio": (1, "p. 59: revisión humana de despidos o sanciones decididos por algoritmos"),
 "ERC": (1, "p. 35, medidas 172 y 173"),
 "Junts": (0, "p. 40, medida 5.3: solo para las personas con discapacidad"),
}),
("Digitalización e IA", "Aumentar los impuestos a las grandes empresas tecnológicas, incluido el Impuesto sobre Servicios Digitales.", {
 "PSOE": (1, "p. 48, medida 131: complementar la tasa Google con medidas sobre grandes tecnológicas y la IA"),
 "Frente Amplio": (1, "p. 52: subir la tasa Google al 15%"),
 "ERC": (0, "p. 34: los beneficios de las tecnológicas deben revertir en la sociedad, sin medida fiscal concreta"),
}),
("Digitalización e IA", "Obligar por ley a las plataformas digitales a hacer transparentes sus algoritmos.", {
 "PSOE": (1, "p. 96, medida 407: Ley de Transparencia Algorítmica"),
 "ERC": (1, "p. 35, medida 172: transparencia de los algoritmos y derecho a cuestionar las decisiones automatizadas"),
 "EH Bildu": (1, "p. 22: transparencia y control sobre las plataformas y sus algoritmos"),
}),
("Digitalización e IA", "Obligar a los asistentes de IA y a las plataformas a ofrecer las lenguas cooficiales en sus interfaces.", {
 "PSOE": (0, "p. 111, medida 484: impulsar modelos de lenguaje abiertos en español y lenguas cooficiales, sin obligación"),
 "Junts": (1, "p. 80, medida 3.1: obligación de ofrecer el catalán, con sanción administrativa"),
 "EH Bildu": (0, "p. 21, apartado 1.12: incorporar el euskera y las lenguas oficiales de forma igualitaria en el desarrollo de la IA con recursos públicos, sin obligación para las plataformas"),
}),
]

N = N + N2
ORDER = ["Vivienda", "Pensiones y Mayores", "Empleo y Salarios", "Autónomos y Pymes",
         "Grandes Empresas e Impuestos", "Sanidad y Educación", "Modelo Territorial y Energía",
         "Inmigración", "Seguridad y Defensa", "Regeneración Democrática", "Digitalización e IA"]
D = sorted(D + N, key=lambda x: ORDER.index(x[0]))

def tipo(v, override):
    if override: return override
    return {1: "apoyo explícito", -1: "rechazo explícito", 0: "parcial o ambigua"}[v]

assert len(TEXTOS) == len(D), (len(TEXTOS), len(D))
out = []
for i, (cat, txt, pos) in enumerate(D, 1):
    bad = set(pos) - set(P)
    assert not bad, bad
    po = {}
    for p in P:
        if p in pos:
            v, f, *ov = pos[p]
            po[p] = {"valor": v, "tipo": tipo(v, ov[0] if ov else None), "fuente": "PDF " + f}
        else:
            po[p] = {"valor": 0, "tipo": "sin mención", "fuente": "No encontrada en el programa (búsqueda por palabras clave)"}
    exp, ej = TEXTOS[i]
    out.append({"id": i, "categoria": cat, "afirmacion": txt, "explicacion": exp, "ejemplo": ej, "posiciones": po})
destino = sys.argv[1] if len(sys.argv) > 1 else __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "preguntas.json")
json.dump(out, open(destino, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
from collections import Counter
sys.stdout.reconfigure(encoding="utf-8")
print(len(out), dict(Counter(o["categoria"] for o in out)))
for c in ORDER:
    sup = {p for o in out if o["categoria"] == c for p, x in o["posiciones"].items() if x["valor"] == 1}
    print(c, "sin ningún +1:", sorted(set(P) - sup))
