from typing import Any, Text, Dict, List  # NUEVO: tipos usados en ActionConsultarDiccionarioNasa
from rasa_sdk import Action, Tracker      # NUEVO: se agrega Tracker para ActionConsultarDiccionarioNasa
from rasa_sdk.executor import CollectingDispatcher

# Diccionarios de traducción
TRADUCCIONES_NASA = {
    "kwe'sx uma kiwe îtxi": "Madre Tierra",
    "nasa we'sxa": "Pueblos indigenas",
    "txanteywe'sxa": "Historia"
}
TRADUCCIONES_NASA_1_2 = {
    "Kwe'sx uma kiwe meewãça": "Sin la Madre Tierra",
    "nasawe'sx fxi'zeçxa çxhãçxha ûsnxi": "no hay tradiciones culturales",
}

TRADUCCIONES_NASA_2 = {
    "eka nasawe'sxa": "Estados",
    "nasa we'sx": "Participación Comunitaria",
    "thêsa kiwe yuwe puiinxitxis": "derechos territoriales tradicionales"
}

TRADUCCIONES_NASA_3 = {
    "çxhab walan u'jn ûsta":"vulnerables"

 }

TRADUCCIONES_NASA_4 = {
    "Çxhaçxçxhaçxha waki'jn u'jwena'w yuwe tuthtxis puuin": "resistiendo  y vamos a luchar"
 }

TRADUCCIONES_NASA_5 = {
    "Çaam atuwe'sxa'": "actores armados",
    "txãntey dxi'j kikxnxitxis kaasxigun": "procesos ancestrales memoriales"
}

TRADUCCIONES_NASA_6 = {
    "fxiy fxiy nasa we'sxa": "diversidad de pueblos indígenas",
    "çxhaçxçxhaçxha yujun ûswa' yuuna": "resistencia"
}

TRADUCCIONES_NASA_7 = {
    "Çxhaçxha yahtxte": "Resistencia pacifica",
    "u'jwena çxhaçxçxhaçxha": "propuesta de transformación"
}

TRADUCCIONES_NASA_8 = {
    "kwe'sx uma kiwes puiinxi": "luchar por nuestra Madre tierra",
    "kiwe pa'ka meh puîn ûsthaw": "liberando nuestra Madre Tierra",
    "kwe'sx uma kiwe puiinxi": "Recuperar de nuestra Madre Tierra"
}

TRADUCCIONES_NASA_9 = {
    "kwe'sx uma kiwe puiinxi dxi'j": "los procesos de la lucha por la tierra",
    "neeyunxa  ûs yahtxna u'jwa'json": "memorias historicas",
    "Kwe'sx uma kiwe pa'ka puuîn": "lucha por la Madre Tierra",
    "txãw yuçxha'wãt fxi'zena'w": "recuperar nuestra dignidad humana"
}

TRADUCCIONES_NASA_10 = {
    "txanteywe'sxa": "ancestrales",
    "Ksxa'w we'sxyak neesnxi": "Seres Espirituales"
}

TRADUCCIONES_NASA_11 = {
    "kwe'sx uma kiwe": "Nuestro Territorio",
    "nasawe'sx fxi'zeçxa çxhãçxha ûsnxi": "Tradiciones Culturales",
    "ukawe'sxa": "Autoridades Propias"
}

TRADUCCIONES_NASA_12 = {
    "kwe'sx fxi'zenxis kçxhaçxhan": "fortalecimiento de los procesos propios",
    "fxi'zenxis uywaja": "armonía"
}
TRADUCCIONES_NASA_13 = {
    "nasa wala pkhakheçxa ûs yahkxnxisa": "fortalecer nuestros cabildos y creando espacios de diálogo"
}

TRADUCCIONES_NASA_14 = {
    "nasa we'sxa": "autonomia territorial"
}

TRADUCCIONES_NASA_15 = {
    "çxhãçxha yujun ûsnxi":"resistencia pacifica"
}
TRADUCCIONES_NASA_16 = { 
    "wãt fxi'zewaja's pakwen u'jnxi": "Plan de Vida",
    "ukawe'sx yu'çenxi yuwe": "Justicia Propia",
    "nasawe'sx pkhakheçxa umna u'jnxi": "Tejido Social",
    "kwe'sx ukawe'sx mjînxi": "Gobierno Propio",
    "wãt wãt fxi'zenxi,  piyayuwe, yu'çenxi": "Salud, Educación y Justicia"
  }
TRADUCCIONES_NASA_17 = {
    "ksxa'w we'sxyak neesnxi": "Espiritualidad Nasa",
    "txãntey nasawe'sx pekunxi kiwe": "Territorio Ancestral del Pueblo Nasa"
}
TRADUCCIONES_NASA_18 = {
    "jwêe sxigkanme": "Autoridad Tradicional",
    "yuumeteyu' yu'çen": "Oralidad",
    "wãt wãt yah fxi’zena": "Convivencia Armonica",
    "nxafxteyu' nwe'sx yuwe": "Defensa de la Familia"
}
# #limpiar comillas
# def clean_Comillas(frase):
#     return frase.replace("’","'")

# Función de traducción segura
def traducir(slot_value, traducciones):
    if not slot_value:
        return ""
    clave = slot_value.strip()
    return traducciones.get(clave, slot_value)  

class ActionTraducirNasa(Action):
    def name(self):
        return "action_frase_1_2_3"  

    def run(self, dispatcher, tracker, domain):
        # Obtener los valores de los slots
        tierra = tracker.get_slot("Territorio_Madre_Tierra")
        autonomia = tracker.get_slot("Autonomia_Territorial")
        historia = tracker.get_slot("Memoria_Historica")

        # Aplicar la traducción
        tierra_trad = traducir(tierra, TRADUCCIONES_NASA)
        autonomia_trad = traducir(autonomia, TRADUCCIONES_NASA)
        historia_trad = traducir(historia, TRADUCCIONES_NASA)


        # Formatear y enviar el mensaje con las traducciones
        mensaje = f" El indígena se refiere a la profunda relación entre {tierra_trad}, la {historia_trad} y la sabiduría de su pueblo. Para los {autonomia_trad}, la tierra es vida, memoria y espiritualidad; su cuidado es colectivo y refleja la autonomía para decidir sobre su uso y protección."
        
        
        dispatcher.utter_message(text=mensaje)
        return []

class ActionTraducirNasa1(Action):
    def name(self):
        return "action_frase_36_31"  

    def run(self, dispatcher, tracker, domain):
        # Obtener los valores de los slots
        ter = tracker.get_slot("Territorio_Madre_Tierra")
        autonomia = tracker.get_slot("Cultura_Autonomia")

        # Aplicar la traducción
        ter_trad = traducir(ter, TRADUCCIONES_NASA_1_2)
        autonomia_trad = traducir(autonomia, TRADUCCIONES_NASA_1_2)

        # Formatear y enviar el mensaje con las traducciones
        mensaje = f" El indígena se refiere que  {ter_trad}, la {autonomia_trad}  ni posibilidad para los pueblos indígenas"
        
        dispatcher.utter_message(text=mensaje)
        return []
    
class ActionTraducirNasa2(Action):
    def name(self):
        return "action_frase_4_5" 

    def run(self, dispatcher, tracker, domain):
        # Obtener los valores de los slots
        estado = tracker.get_slot("Estados")
        participacion = tracker.get_slot("Participacion_Comunitaria")
        derechoT = tracker.get_slot("Derecho_Territorial")

        # Aplicar la traducción
        estado_trad = traducir(estado, TRADUCCIONES_NASA_2)
        participacion_trad = traducir(participacion, TRADUCCIONES_NASA_2)
        derechoT_trad = traducir(derechoT, TRADUCCIONES_NASA_2)

        # Formatear y enviar el mensaje con las traducciones
        mensaje = f"El indígena se refiere al derecho de ser consultado de buena fe por los {estado_trad} antes de que se aprueben proyectos que afecten sus tierras. Sin embargo, estos han ignorado históricamente la {participacion_trad} y los { derechoT_trad} de los pueblos indígenas, priorizando intereses externos."

        dispatcher.utter_message(text=mensaje)
        return []

class ActionTraducirNasa3(Action):
    def name(self):
        return "action_frase_6" 

    def run(self, dispatcher, tracker, domain):
        # Obtener los valores de los slots
        desplazamiento= tracker.get_slot("Desplazamiento")
        print(f"Valor slot Desplazamiento: '{desplazamiento}'")

        # Aplicar la traducción
        desplazamiento_trad = traducir(desplazamiento, TRADUCCIONES_NASA_3)

        # Formatear y enviar el mensaje con las traducciones
        mensaje = f"El indigena se refiere  al conflicto armado en especial las personas {desplazamiento_trad}"
        dispatcher.utter_message(text=mensaje)
        return []

class ActionTraducirNasa4(Action):
    def name(self):
        return "action_frase_50" 

    def run(self, dispatcher, tracker, domain):
        # Obtener los valores de los slots
        rUnidad = tracker.get_slot("Resistencia_Unidad")

        # Aplicar la traducción
        unidad_trad = traducir(rUnidad, TRADUCCIONES_NASA_4)

        # Formatear y enviar el mensaje con las traducciones
        mensaje = f"El indigena se refiere que vamos a seguir {unidad_trad} sin olvidar el tejido social."
        dispatcher.utter_message(text=mensaje)
        return []

class ActionTraducirNasa5(Action):
    def name(self):
        return "action_frase_43_45" 

    def run(self, dispatcher, tracker, domain):
        # Obtener los valores de los slots
        conflicto = tracker.get_slot("Conflicto_Armado")
        historia = tracker.get_slot("Memoria_Historica")

        # Aplicar la traducción
        conflicto_trad = traducir(conflicto, TRADUCCIONES_NASA_5)
        historia_trad = traducir(historia, TRADUCCIONES_NASA_5)

        # Formatear y enviar el mensaje con las traducciones
        mensaje = f"El indigena se refiere {conflicto_trad} han dejado profundas heridas marcando dolorosos momentos en los {historia_trad} del Cauca "
        dispatcher.utter_message(text=mensaje)
        return []

class ActionTraducirNasa6(Action):
    def name(self):
        return "action_frase_42_46" 

    def run(self, dispatcher, tracker, domain):
        # Obtener los valores de los slots
        diversidad = tracker.get_slot("Diversidad_Etnica_Cultural")
        resistencia = tracker.get_slot("Resistencia_Pacificica")

        # Aplicar la traducción
        diversidad_trad = traducir(diversidad, TRADUCCIONES_NASA_6)
        resistencia_trad = traducir(resistencia, TRADUCCIONES_NASA_6)

        # Formatear y enviar el mensaje con las traducciones
        mensaje = f"El indigena se refiere a construir un pais que respete {diversidad_trad} se ha unido a una sola voz {resistencia_trad}"
        dispatcher.utter_message(text=mensaje)
        return []
    
class ActionTraducirNasa7(Action):
    def name(self):
        return "action_frase_49" 

    def run(self, dispatcher, tracker, domain):
        # Obtener los valores de los slots
        resistencia = tracker.get_slot("Resistencia_Pacifica")
        caminoR = tracker.get_slot("Caminos_Resistencia")

        # Aplicar la traducción
        resistencia_trad = traducir(resistencia, TRADUCCIONES_NASA_7)
        caminoR_trad = traducir(caminoR, TRADUCCIONES_NASA_7)

        # Formatear y enviar el mensaje con las traducciones
        mensaje = f"El indigena se refiere a la {resistencia_trad} surge como {caminoR_trad} para la comunidad."
        dispatcher.utter_message(text=mensaje)
        return []

class ActionTraducirNasa8(Action):
    def name(self):
        return "action_frase_33_34_35" 

    def run(self, dispatcher, tracker, domain):
        # Obtener los valores de los slots
        lucha_tierras = tracker.get_slot("Recuperacion_Tierras_Resguardo")
        libertad_tierras = tracker.get_slot("Recuperacion_Tierras_Resguardo")
        recuper_tierras = tracker.get_slot("Recuperacion_Tierras_Resguardo")

        # Aplicar la traducción
        lucha_trad = traducir(lucha_tierras, TRADUCCIONES_NASA_8)
        libertad_trad = traducir(libertad_tierras, TRADUCCIONES_NASA_8)
        recup_trad = traducir(recuper_tierras, TRADUCCIONES_NASA_8)

        # Formatear y enviar el mensaje con las traducciones
        mensaje = f"El indigena se refiere a la {lucha_trad} donde el departamento del Cauca estamos {libertad_trad} y {recup_trad} ha sido una causa histórica del movimiento indigena."
        dispatcher.utter_message(text=mensaje)
        return []

class ActionTraducirNasa9(Action):
    def name(self):
        return "action_frase_38_39" 

    def run(self, dispatcher, tracker, domain):
        # Obtener los valores de los slots
        proceso_tierras = tracker.get_slot("Recuperacion_Tierras_Resguardo")
        historico = tracker.get_slot("Memoria_Historico")
        lucha_tierras = tracker.get_slot("Recuperacion_Tierras_Resguardo")
        recuper = tracker.get_slot("(Dignidad_Humana")

        # Aplicar la traducción
        proceso_trad = traducir(proceso_tierras, TRADUCCIONES_NASA_9)
        historico_trad = traducir(historico, TRADUCCIONES_NASA_9)
        lucha_trad = traducir(lucha_tierras, TRADUCCIONES_NASA_9)
        recup_trad = traducir(recuper, TRADUCCIONES_NASA_9)

        # Formatear y enviar el mensaje con las traducciones
        mensaje = f"El indigena se refiere a la {proceso_trad} son tambien{historico_trad}  y la {lucha_trad}  tambien es  {recup_trad}"
        dispatcher.utter_message(text=mensaje)
        return []

class ActionTraducirNasa10(Action):
    def name(self):
        return "action_frase_41_48_30_18" 

    def run(self, dispatcher, tracker, domain):
        # Obtener los valores de los slots
        historico = tracker.get_slot("Memoria_Historica")
        esp = tracker.get_slot("Espiritualidad_Nasa")


        # Aplicar la traducción
        historico_trad = traducir(historico, TRADUCCIONES_NASA_10)
        esp_trad = traducir(esp, TRADUCCIONES_NASA_10)

        # Formatear y enviar el mensaje con las traducciones
        mensaje = f"El indígena se refiere a un ser que, desde su cosmovisión y {esp_trad}, ha tejido procesos {historico_trad} memoriales en defensa de la vida y el territorio. Estos procesos fortalecen la resistencia frente a la violencia, guiados por los {esp_trad} y la espiritualidad nasa. Comprender estas memorias vivas permite transformar el presente y construir un futuro más justo y armonioso."
        dispatcher.utter_message(text=mensaje)
        return []

class ActionTraducirNasa11(Action):
    def name(self):
        return "action_frase_37_40_45_19" 

    def run(self, dispatcher, tracker, domain):
        # Obtener los valores de los slots
        defensa = tracker.get_slot("Defensa_Territorio")
        autonomia  = tracker.get_slot("Cultura_Autonomia")
        autoridad  = tracker.get_slot("Autoridad_Propia")
        # Aplicar la traducción
        defensa_trad = traducir(defensa, TRADUCCIONES_NASA_11)
        autonomia_trad = traducir(autonomia, TRADUCCIONES_NASA_11)
        autoridad_trad = traducir(autoridad, TRADUCCIONES_NASA_11)

        # Formatear y enviar el mensaje con las traducciones
        mensaje = f"El indigena se refiere cuando {defensa_trad} ha enfrentado intereses extractivos y armados, siendo las {autonomia_trad} han sido atacadas, pero no han podido vencer, y aun las {autoridad_trad} han sufrido amenazas y asesinatos"
        dispatcher.utter_message(text=mensaje)
        return []

class ActionTraducirNasa12(Action):
    def name(self):
        return "action_frase_47" 

    def run(self, dispatcher, tracker, domain):
        # Obtener los valores de los slots
        fortalecimiento = tracker.get_slot("Gobierno_Propio")
        armonia  = tracker.get_slot("Convivencia_Armonica")

        """
        "kwe'sx fxi'zenxis kçxhaçxhan": "fortalecimiento de los procesos propios",
        "fxi'zenxis uywaja": "armonía"
        """
        # Aplicar la traducción
        fort_trad = traducir(fortalecimiento, TRADUCCIONES_NASA_12)
        arm_trad = traducir(armonia, TRADUCCIONES_NASA_12)

        # Formatear y enviar el mensaje con las traducciones
        mensaje = f"El indigena se refiere al {fort_trad}  es el camino a la paz en {arm_trad}"
        dispatcher.utter_message(text=mensaje)
        return []
    

class ActionTraducirNasa13(Action):
    def name(self):
        return "action_frase_32" 

    def run(self, dispatcher, tracker, domain):
        # Obtener los valores de los slots
        cbildo = tracker.get_slot("Cabildo_Abierto")
        # Aplicar la traducción
        cbildo_trad = traducir(cbildo, TRADUCCIONES_NASA_13)

        # Formatear y enviar el mensaje con las traducciones
        mensaje = f"El indigena se refiere al La lucha política pacífica para {cbildo_trad} como expresión de resistencia y unidad."
        dispatcher.utter_message(text=mensaje)
        return []

class ActionTraducirNasa14(Action):
    def name(self):
        return "action_frase_14" 

    def run(self, dispatcher, tracker, domain):
        # Obtener los valores de los slots
        autonomia = tracker.get_slot("Autonomia_Territorial")

        # Aplicar la traducción
        autonomia_trad = traducir(autonomia, TRADUCCIONES_NASA_14)

        # Formatear y enviar el mensaje con las traducciones
        mensaje = f"El indigena se refiere a la {autonomia_trad}  de los pueblos indigenas es amenazada por actores externos que busca explotar sus recursos naturales y territoriales"
        dispatcher.utter_message(text=mensaje)
        return []
class ActionTraducirNasa15(Action):
    def name(self):
        return "action_frase_15" 

    def run(self, dispatcher, tracker, domain):
        # Obtener los valores de los slots
        resistencia = tracker.get_slot("Resistencia_Pacifica")

        # Aplicar la traducción
        resistencia_trad = traducir(resistencia, TRADUCCIONES_NASA_15)
        
        # Formatear y enviar el mensaje con las traducciones
        mensaje = f"El indigena se refiere a la {resistencia_trad}  de los pueblos indígenas se fortalece a través de mingas y congresos regionales que buscan la defensa de sus derechos."

        dispatcher.utter_message(text=mensaje)
        return []

class ActionTraducirNasa16(Action):
    def name(self):
        return "action_frase_27_28" 

    def run(self, dispatcher, tracker, domain):
        # Obtener los valores de los slots
        planVida = tracker.get_slot("Plan_de_Vida")
        justicia = tracker.get_slot("Justicia_Propia")
        tejido = tracker.get_slot("Tejido_Social")
        gobierno = tracker.get_slot("Gobierno_Propio")
        salud = tracker.get_slot("Salud_Educacion_Justicia")

        # Aplicar la traducción
        planVida_trad = traducir(planVida, TRADUCCIONES_NASA_16)
        justicia_trad = traducir(justicia, TRADUCCIONES_NASA_16)
        tejido_trad = traducir(tejido, TRADUCCIONES_NASA_16)
        gobierno_trad = traducir(gobierno, TRADUCCIONES_NASA_16)
        salud_trad = traducir(salud, TRADUCCIONES_NASA_16)

        # Formatear y enviar el mensaje con las traducciones
        mensaje = f"El indígena se refiere a un ser que construye su {planVida_trad} de manera autónoma, desde cada resguardo, guiado por su derecho propio y principios ancestrales {justicia_trad}.Este {planVida_trad} se organiza en distintos tejidos como el {tejido_trad}, el {gobierno_trad} y los sistemas propios —{salud_trad}—, con el fin de garantizar la pervivencia y la armonía del pueblo indígena.."
        
        dispatcher.utter_message(text=mensaje)
        return []

class ActionTraducirNasa17(Action):
    def name(self):
        return "action_frase_24_25" 

    def run(self, dispatcher, tracker, domain):
        # Obtener los valores de los slots
        espiritualidad = tracker.get_slot("Espiritualidad_Nasa")
        territorio = tracker.get_slot("Territorio_Ancestral_Pueblo_Nasa")

        # Aplicar la traducción
        espiritualidad_trad = traducir(espiritualidad, TRADUCCIONES_NASA_17)
        territorio_trad = traducir(territorio, TRADUCCIONES_NASA_17)

        # Formatear y enviar el mensaje con las traducciones
        mensaje = f"El indígena se refiere a un ser en profunda conexión con la madre naturaleza, que orienta su vida desde la sabiduría de los mayores y la {espiritualidad_trad}. Esta espiritualidad permite comprender la palabra, los símbolos, sueños, señas y visiones, guiadas por los espíritus de la madre naturaleza. Para el pueblo nasa, el {territorio_trad} no es solo un espacio físico, sino la existencia misma, concebida en tres dimensiones: el espacio celeste, la tierra y el espacio subterráneo, donde se manifiesta la vida en su totalidad.."
        
        dispatcher.utter_message(text=mensaje)
        return []

class ActionTraducirNasa18(Action):
    def name(self):
        return "action_frase_20_21" 

    def run(self, dispatcher, tracker, domain):
        # Obtener los valores de los slots
        autoridad = tracker.get_slot("Autoridad_Tradicional")
        oralidad = tracker.get_slot("Oralidad")
        convivencia = tracker.get_slot("Convivencia_Armonica")
        defensa = tracker.get_slot("Defensa_Familia")

        # Aplicar la traducción
        autoridad_trad = traducir(autoridad, TRADUCCIONES_NASA_18)
        oralidad_trad = traducir(oralidad, TRADUCCIONES_NASA_18)
        convivencia_trad = traducir(convivencia, TRADUCCIONES_NASA_18)
        defensa_trad = traducir(defensa, TRADUCCIONES_NASA_18)
        # Formatear y enviar el mensaje con las traducciones
        mensaje = f"El indígena se refiere a la importancia de la {autoridad_trad} y la {oralidad_trad} en la construcción de una convivencia armoniosa. La {convivencia_trad} se basa en el respeto mutuo y la defensa de la familia, donde cada miembro tiene un papel fundamental. La {defensa_trad} es esencial para preservar estos valores y garantizar el bienestar de la comunidad."


# ==============================================================================
# NUEVO: Acción personalizada para consultar el glosario Nasa Yuwe (Plan de Vida)
# ==============================================================================
class ActionConsultarDiccionarioNasa(Action):
    def name(self) -> Text:
        return "action_consultar_diccionario_nasa"

    def run(
        self,
        dispatcher: CollectingDispatcher,
        tracker: Tracker,
        domain: Dict[Text, Any],
    ) -> List[Dict[Text, Any]]:
        # NUEVO: Glosario de términos culturales y autoridades en Nasa Yuwe
        glosario_nasa = {
            "ne'jwe'sx": "Gobernador(a) o autoridad tradicional principal del Cabildo.",
            "the'sa ne'jwe'sx": "Gobernador tradicional con facultades espirituales y orientadoras.",
            "puýaksa": "Vicegobernador(a) o autoridad suplente dentro de la Plana Mayor.",
            "sa't ne'jwe'sx": "Cacique o Capitán del Cabildo.",
            "yu'txpëësa": "Consejero tradicional de la comunidad.",
            "ec fxi'sa": "Secretario(a) General del Cabildo.",
            "vxu jxawsa": "Tesorero(a) comunitario(a).",
            "thegu wala": "Fiscal Mayor del Cabildo.",
            "kmaajxi'sa wala": "Alcalde Mayor.",
            "yaatulwe'sx": "Comisario Mayor encargado del orden interno y convivencia.",
            "nasa pkhaksa": "Alguacil del Cabildo (autoridad de apoyo logístico y comunitario).",
            "yuwe thuthe'sa wala": "Alguacil Mayor.",
            "kiwe thegsa": "Guardia Indígena (defensores de la vida, el territorio y la cultura).",
            "the wala": "Médico espiritual ancestral, sabedor tradicional y armonizador de la comunidad.",
            "ksa'w walawe'sx": "Espíritus mayores y tutelares de la naturaleza.",
            "nasa küh wala": "Asamblea General comunitaria (máxima instancia de consulta y decisión).",
            "kwe'sx kiwe": "Nuestra Madre Tierra / Territorio ancestral.",
            "tulpa": "El fogón tradicional de tres piedras; espacio de consejo, sabiduría y transmisión cultural oral familiar.",
            "tul": "Huerta tradicional y huerto medicinal familiar o comunitario.",
            "saakhelu": "Ritual sagrado del despertar y recibimiento de las semillas (julio - agosto).",
            "cxapuc": "Ritual de ofrenda y pagamento en noviembre dedicado a los espíritus de los mayores difuntos.",
            "jigra": "Tejido artesanal tradicional en lana o fique para cargar cosechas y alimentos.",
            "cuantandera": "Bolso tejido tradicional exclusivo de los médicos ancestrales para sus elementos de curación.",
            "chumbe": "Faja tejida que usan las madres para proteger y cargar a los bebés.",
            "ruana": "Tejido de abrigo elaborado por las mujeres, conocido como el tejido de la vida.",
            "kwe'sx fxi'w": "Semillas de Vida (escuela comunitaria y programa de primera infancia).",
        }

        # Extrae la entidad del slot o, si no existe, usa el último mensaje del usuario
        texto_usuario = tracker.get_slot("palabra_nasa") or tracker.latest_message.get("text", "")
        texto_limpio = texto_usuario.lower()

        encontrado = False
        # Se ordena de mayor a menor longitud para priorizar términos compuestos (ej. "the'sa ne'jwe'sx" antes que "ne'jwe'sx")
        for palabra, definicion in sorted(glosario_nasa.items(), key=lambda x: len(x[0]), reverse=True):
            if palabra in texto_limpio:
                dispatcher.utter_message(
                    text=f"Término en Nasa Yuwe:\n**{palabra.capitalize()}**: {definicion}"
                )
                encontrado = True
                break

        if not encontrado:
            dispatcher.utter_message(
                text="En el Cabildo Nasa Ukawe'sx Tha', el Nasa Yuwe es nuestra lengua materna viva. Puedes preguntarme por autoridades (Ne'jwe'sx, Puýaksa, The Wala, Kiwe Thegsa), rituales (Saakhelu, Cxapuc) o elementos culturales (Tulpa, Tul, Jigra, Chumbe)."
            )

        return []
# ==============================================================================
# FIN NUEVO: ActionConsultarDiccionarioNasa
# ==============================================================================
