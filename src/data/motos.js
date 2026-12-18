// ============================================================
//  MOTOS — TU ÚNICO ARCHIVO DE TRABAJO
// ============================================================
//  Para AÑADIR una moto: copia un bloque { ... } entero,
//  pégalo dentro de la lista y cambia los datos.
//  Para QUITAR una moto: borra su bloque (o pon estado: "Vendida").
//
//  El "slug" es la parte de la URL: la moto se verá en
//  /motos/yamaha-xsr-700  — usa solo minúsculas y guiones.
//
//  Las fotos van en  public/img/  y aquí pones solo el nombre.
//  La primera foto del array es la principal.
//
//  Campos obligatorios: slug, marca, modelo, categoria, anio, km,
//  precio, estado, fotos (>=1), cilindrada, potencia, combustible,
//  carnet, descripcion.  Estado válido: "Disponible" | "Reservada" | "Vendida".
//
//  Campos opcionales estructurados (se validan si los usas):
//    orden (número, para forzar el orden), garantiaMeses (número),
//    fechaPublicacion / fechaActualizacion / fechaVenta ("AAAA-MM-DD"),
//    transferenciaIncluida (true si el cambio de nombre va incluido
//    en el precio; si no lo pones, la ficha no lo promete).
//
//  La ficha solo anuncia "Garantía incluida" si la moto tiene la
//  línea "Garantía" en sus especificaciones.
//
//  ── SECCIÓN "PARA REPARAR" ──────────────────────────────────
//  Por defecto una moto pertenece a la venta normal (con garantía
//  y transferencia incluidas). Si la moto se vende TAL CUAL, con
//  desperfectos conocidos y sin garantía, añade:
//
//      seccion: "reparacion",
//      imperfecciones: [
//        "Carenado lateral derecho rayado",
//        "Batería que no mantiene la carga",
//      ],
//
//  Esas motos NO salen en el catálogo general ni en las landings
//  de categoría: van solo a /motos-para-reparar-granada/, con el
//  aviso de venta sin garantía y la lista de desperfectos visible
//  en la tarjeta y en la ficha.
//
//  El campo "imperfecciones" es obligatorio (mínimo 1) cuando
//  seccion vale "reparacion": es lo que hace honesto el anuncio.
//
//  Antes de publicar, ejecuta:  npm run validate:data
//  Comprueba slugs únicos, estados, precios, fotos existentes, etc.
// ============================================================

export const motos = [
  {
    slug: "yamaha-tricity-300-2021",
    marca: "Yamaha",
    modelo: "Tricity 300",
    categoria: "Scooter · Triciclo",
    anio: 2021,
    km: 22346,
    precio: 5590,
    estado: "Disponible",            // "Disponible" | "Reservada" | "Vendida"
    destacada: true,                 // true = sale primero en el catálogo
    transferenciaIncluida: true,     // el cambio de nombre va incluido en el precio
    garantiaMeses: 12,
    fotos: [
      "yamaha-tricity-300-2021-1.jpg",
      "yamaha-tricity-300-2021-2.jpg",
      "yamaha-tricity-300-2021-3.jpg",
      "yamaha-tricity-300-2021-4.jpg",
      "yamaha-tricity-300-2021-5.jpg",
      "yamaha-tricity-300-2021-6.jpg",
      "yamaha-tricity-300-2021-7.jpg",
      "yamaha-tricity-300-2021-8.jpg",
      "yamaha-tricity-300-2021-9.jpg",
      "yamaha-tricity-300-2021-10.jpg",
      "yamaha-tricity-300-2021-11.jpg",
      "yamaha-tricity-300-2021-12.jpg",
      "yamaha-tricity-300-2021-13.jpg",
    ],
    // Datos rápidos (los 4 de arriba)
    cilindrada: "300 cc",
    potencia: "27,6 CV",
    combustible: "Gasolina",
    carnet: "B",
    // Ficha técnica completa
    especificaciones: {
      "Motor": "Monocilíndrico · 4 tiempos",
      "Cambio": "Automático CVT",
      "Sistema delantero": "Doble rueda delantera",
      "Cúpula": "Sport original de Yamaha",
      "Puños": "Calefactables",
      "Bajo el asiento": "Hueco para dos cascos",
      "Neumáticos": "En muy buen estado",
      "ITV": "En vigor",
      "Color": "Gris mate",
      "Garantía": "12 meses",
      "Ubicación": "Granada",
    },
    descripcion: [
      "Yamaha Tricity 300 del año 2021 con 22.346 km, en gris mate. El scooter de tres ruedas de Yamaha: la doble rueda delantera da un aplomo extra en curvas, con lluvia y sobre firme irregular, y se conduce con carnet B.",
      "Viene con la cúpula Sport original de Yamaha y puños calefactables, y bajo el asiento caben dos cascos. Los neumáticos están en muy buen estado y tiene la ITV en vigor.",
      "Es una moto que vuela: la última Tricity que tuvimos se vendió en una semana.",
      "Se vende por 5.590 €, con el cambio de nombre incluido y 1 año de garantía. Disponible en Granada.",
    ],
  },

  {
    slug: "honda-forza-125-2025",
    marca: "Honda",
    modelo: "Forza 125",
    categoria: "Scooter · Maxiscooter",
    anio: 2025,
    km: 8450,
    precio: 4250,
    estado: "Reservada",             // "Disponible" | "Reservada" | "Vendida"
    destacada: true,                 // true = sale primero en el catálogo
    transferenciaIncluida: true,     // el cambio de nombre va incluido en el precio
    fotos: [
      "honda-forza-125-2025-1.jpg",
      "honda-forza-125-2025-2.jpg",
      "honda-forza-125-2025-3.jpg",
      "honda-forza-125-2025-4.jpg",
      "honda-forza-125-2025-5.jpg",
      "honda-forza-125-2025-6.jpg",
      "honda-forza-125-2025-7.jpg",
      "honda-forza-125-2025-8.jpg",
      "honda-forza-125-2025-9.jpg",
    ],
    // Datos rápidos (los 4 de arriba)
    cilindrada: "125 cc",
    potencia: "15 CV",
    combustible: "Gasolina",
    carnet: "A1 / B + 3 años",
    // Ficha técnica completa
    especificaciones: {
      "Motor": "Monocilíndrico eSP+ · 4 tiempos · 125 cc · Refrigeración líquida",
      "Potencia": "15 CV",
      "Cambio": "Automático CVT",
      "Frenos": "Disco delante y detrás, con ABS",
      "Ruedas": "15\" delante · 14\" detrás",
      "Cúpula": "Pantalla frontal regulable",
      "Iluminación": "LED",
      "Mantenimiento": "Revisiones en concesionario oficial Honda",
      "Plazas": "2",
      "Color": "Azul",
      "Garantía": "Oficial (en vigor)",
      "Ubicación": "Granada",
    },
    descripcion: [
      "Honda Forza 125 del año 2025 con 8.450 km, en azul. Un scooter prácticamente nuevo, de diseño estilizado y moderno, pensado para moverse a diario por la ciudad con la comodidad de un maxiscooter.",
      "Monta el monocilíndrico eSP+ de 125 cc de Honda, refrigerado por líquido, con cambio automático y frenos de disco con ABS. Pantalla frontal regulable para adaptar la protección al viento e iluminación LED integrada. Se conduce con carnet A1 o con el B y tres años de antigüedad.",
      "Tiene todas las revisiones hechas en concesionario oficial Honda y todavía conserva la garantía oficial.",
      "Se vende por 4.250 €, con la transferencia incluida en el precio. Ahora mismo está reservada. En Granada.",
    ],
  },

  {
    slug: "yamaha-xmax-125-2015",
    marca: "Yamaha",
    modelo: "XMAX 125",
    categoria: "Scooter · Urbana",
    anio: 2015,
    km: 32800,
    precio: 1950,
    estado: "Disponible",            // "Disponible" | "Reservada" | "Vendida"
    destacada: true,                 // true = sale primero en el catálogo
    fotos: [
      "yamaha-xmax-125-2015-1.jpg",
      "yamaha-xmax-125-2015-2.jpg",
      "yamaha-xmax-125-2015-3.jpg",
      "yamaha-xmax-125-2015-4.jpg",
      "yamaha-xmax-125-2015-5.jpg",
      "yamaha-xmax-125-2015-6.jpg",
      "yamaha-xmax-125-2015-7.jpg",
      "yamaha-xmax-125-2015-8.jpg",
    ],
    // Datos rápidos (los 4 de arriba)
    cilindrada: "125 cc",
    potencia: "14 CV",
    combustible: "Gasolina",
    carnet: "A1 / B + 3 años",
    // Ficha técnica completa
    especificaciones: {
      "Motor": "Monocilíndrico · 4 tiempos · 125 cc · Refrigeración líquida",
      "Potencia": "14 CV",
      "Cambio": "Automático CVT",
      "Frenos": "Disco delante y detrás",
      "Ruedas": "15\" delante · 14\" detrás",
      "Llaves": "2 (incluida la llave roja maestra)",
      "ITV": "En vigor",
      "Plazas": "2",
      "Color": "Negro",
      "Venta": "En gestión de venta · cambio de nombre no incluido · precio no negociable",
      "Ubicación": "Granada",
    },
    descripcion: [
      "Yamaha XMAX 125 del año 2015 con 32.800 km, en negro. Uno de los scooters 125 más vendidos y con mejor fama de fiable, en la generación con la estética más afilada de la saga.",
      "Monocilíndrico de 125 cc refrigerado por líquido, cambio automático y frenos de disco delante y detrás. Rueda de 15 pulgadas delante y 14 detrás, asiento amplio para dos y buen hueco bajo el asiento. Se conduce con carnet A1 o con el B y tres años de antigüedad.",
      "ITV en vigor. Se entrega con sus dos llaves, incluida la llave roja maestra, que es la que permite programar llaves nuevas si algún día hace falta.",
      "La moto está en gestión de venta y sale por 1.950 €, precio no negociable. El cambio de nombre no está incluido en el precio. Disponible en Granada.",
    ],
  },

  {
    slug: "yamaha-tenere-700-2022",
    marca: "Yamaha",
    modelo: "Ténéré 700",
    categoria: "Trail",
    anio: 2022,
    km: 9000,
    precio: 9500,
    estado: "Disponible",            // "Disponible" | "Reservada" | "Vendida"
    destacada: true,                 // true = sale primero en el catálogo
    fotos: [
      "yamaha-tenere-700-2022-1.jpg",
      "yamaha-tenere-700-2022-2.jpg",
      "yamaha-tenere-700-2022-3.jpg",
      "yamaha-tenere-700-2022-4.jpg",
      "yamaha-tenere-700-2022-5.jpg",
    ],
    // Datos rápidos (los 4 de arriba)
    cilindrada: "689 cc",
    potencia: "73 CV",
    combustible: "Gasolina",
    carnet: "A",
    // Ficha técnica completa
    especificaciones: {
      "Motor": "Bicilíndrico en línea CP2 · 4 tiempos · 689 cc · Refrigeración líquida",
      "Potencia": "73 CV a 9.000 rpm",
      "Par máximo": "68 Nm a 6.500 rpm",
      "Cambio": "Manual de 6 velocidades",
      "Transmisión final": "Cadena",
      "Frenos": "Doble disco delante (282 mm) y disco detrás (245 mm), con ABS",
      "Ruedas": "Radios · 21\" delante · 18\" detrás",
      "Neumáticos": "De tacos para uso mixto",
      "Suspensión": "Horquilla con cartuchos Andreani, 3 cm más larga",
      "Asiento": "Rally (se entrega también el original)",
      "Depósito": "16 l",
      "Color": "Azul, decoración Monster Energy",
      "Garantía": "Oficial ampliada",
      "Ubicación": "Granada",
    },
    descripcion: [
      "Yamaha Ténéré 700 del año 2022 con 9.000 km, en azul con la decoración Monster Energy. La trail media de referencia para quien quiere salir del asfalto de verdad sin renunciar a hacer kilómetros por carretera.",
      "Monta el bicilíndrico CP2 de 689 cc de Yamaha, con 73 CV y un par muy lleno desde abajo: suave y dócil en pistas y con empuje de sobra para viajar. Ruedas de radios de 21 y 18 pulgadas, como una trail de campo de las de siempre.",
      "Esta unidad viene preparada para el campo: cartuchos de horquilla Andreani con 3 cm más de recorrido, neumáticos de tacos para uso mixto y asiento rally. Con la moto se entrega también el asiento original.",
      "Mantiene la garantía oficial ampliada. Se vende por 9.500 €. Disponible en Granada.",
    ],
  },

  {
    slug: "bmw-f-800-gs-adventure-2017",
    marca: "BMW",
    modelo: "F 800 GS Adventure",
    categoria: "Trail",
    anio: 2017,
    km: 30600,
    precio: 8299,
    estado: "Disponible",            // "Disponible" | "Reservada" | "Vendida"
    destacada: true,                 // true = sale primero en el catálogo
    transferenciaIncluida: true,     // el cambio de nombre va incluido en el precio
    fotos: [
      "bmw-f-800-gs-adventure-2017-1.jpg",
      "bmw-f-800-gs-adventure-2017-2.jpg",
      "bmw-f-800-gs-adventure-2017-3.jpg",
      "bmw-f-800-gs-adventure-2017-4.jpg",
      "bmw-f-800-gs-adventure-2017-5.jpg",
      "bmw-f-800-gs-adventure-2017-6.jpg",
      "bmw-f-800-gs-adventure-2017-7.jpg",
      "bmw-f-800-gs-adventure-2017-8.jpg",
      "bmw-f-800-gs-adventure-2017-9.jpg",
      "bmw-f-800-gs-adventure-2017-10.jpg",
      "bmw-f-800-gs-adventure-2017-11.jpg",
      "bmw-f-800-gs-adventure-2017-12.jpg",
    ],
    // Datos rápidos (los 4 de arriba)
    cilindrada: "798 cc",
    potencia: "85 CV",
    combustible: "Gasolina",
    carnet: "A",
    // Ficha técnica completa
    especificaciones: {
      "Motor": "Bicilíndrico en línea · 4 tiempos · 798 cc · Refrigeración líquida",
      "Potencia": "85 CV a 7.500 rpm",
      "Par máximo": "83 Nm a 5.750 rpm",
      "Cambio": "Manual de 6 velocidades",
      "Transmisión final": "Cadena",
      "Frenos": "Doble disco delante y disco detrás, con ABS desconectable",
      "Control de tracción": "ASC desconectable",
      "Modos de conducción": "Rain, Road, Enduro y Enduro Pro",
      "Suspensión": "Adaptativa ESA: Confort, Normal y Sport",
      "Ruedas": "Radios · 21\" delante · 17\" detrás",
      "Depósito": "24 l",
      "Defensas": "Defensas de motor integradas",
      "Faros auxiliares": "Sí",
      "Puños calefactables": "Sí",
      "Maletas": "Soporte para maletas laterales",
      "ITV": "Hasta 07/2028",
      "Color": "Rojo",
      "Garantía": "12 meses",
      "Ubicación": "Granada",
    },
    descripcion: [
      "BMW F 800 GS Adventure del año 2017 con 30.600 km, en rojo. La versión más viajera de la F 800 GS: depósito de 24 litros, más protección y una postura pensada para rutas largas, dentro y fuera del asfalto.",
      "Motor bicilíndrico de 798 cc con 85 CV y cambio de seis velocidades. Esta unidad va muy completa de electrónica: modos de conducción Rain, Road, Enduro y Enduro Pro, ABS y control de tracción desconectables y suspensión adaptativa ESA con ajustes Confort, Normal y Sport.",
      "Equipada para viajar: defensas de motor integradas, faros auxiliares, puños calefactables y soporte para maletas laterales. ITV en vigor hasta julio de 2028.",
      "Se vende por 8.299 €, con cambio de nombre y 12 meses de garantía incluidos. Disponible en Granada.",
    ],
  },

  {
    slug: "yamaha-yzf-r6-2006",
    marca: "Yamaha",
    modelo: "YZF-R6",
    categoria: "Deportiva",
    anio: 2006,
    km: 33600,
    precio: 5490,
    estado: "Disponible",            // "Disponible" | "Reservada" | "Vendida"
    destacada: true,                 // true = sale primero en el catálogo
    transferenciaIncluida: true,     // el cambio de nombre va incluido en el precio
    fotos: [
      "yamaha-yzf-r6-2006-1.jpg",
      "yamaha-yzf-r6-2006-2.jpg",
      "yamaha-yzf-r6-2006-3.jpg",
      "yamaha-yzf-r6-2006-4.jpg",
      "yamaha-yzf-r6-2006-5.jpg",
      "yamaha-yzf-r6-2006-6.jpg",
      "yamaha-yzf-r6-2006-7.jpg",
      "yamaha-yzf-r6-2006-8.jpg",
      "yamaha-yzf-r6-2006-9.jpg",
      "yamaha-yzf-r6-2006-10.jpg",
      "yamaha-yzf-r6-2006-11.jpg",
    ],
    // Datos rápidos (los 4 de arriba)
    cilindrada: "599 cc",
    potencia: "127 CV",
    combustible: "Gasolina",
    carnet: "A",
    // Ficha técnica completa
    especificaciones: {
      "Motor": "Tetracilíndrico en línea · 4 tiempos · 599 cc · Refrigeración líquida",
      "Potencia": "127 CV a 14.500 rpm",
      "Acelerador": "Electrónico YCC-T",
      "Cambio": "Manual de 6 velocidades",
      "Transmisión final": "Cadena",
      "Frenos": "Doble disco delante con pinzas radiales y disco detrás",
      "Neumáticos": "120/70-17 delante · 180/55-17 detrás",
      "Escape": "MIVV no homologado (se entrega también el original)",
      "Filtro de aire": "De alto flujo K&N",
      "Historial": "Sin siniestros ni caídas",
      "ITV": "En vigor",
      "Color": "Negro",
      "Ubicación": "Granada",
    },
    descripcion: [
      "Yamaha YZF-R6 del año 2006 con 33.600 km, en negro. Una supersport de 600 de las que han hecho historia, en un estado inmejorable: sin siniestros ni caídas y muy, muy cuidada.",
      "Tetracilíndrico de 599 cc capaz de subir de vueltas como pocos, con 127 CV a 14.500 rpm y acelerador electrónico YCC-T, que esta generación estrenó en una moto de serie. Chasis y frenos de pinzas radiales hechos para disfrutar en carretera de curvas y en circuito.",
      "Monta un escape MIVV, que no está homologado, y con la moto se entrega también el escape original. Lleva además filtro de aire de alto flujo K&N. ITV en vigor.",
      "Se vende por 5.490 €, con cambio de nombre incluido. Disponible en Granada.",
    ],
  },

  {
    slug: "honda-nc750x-dct-2019",
    marca: "Honda",
    modelo: "NC750X DCT",
    categoria: "Trail",
    anio: 2019,
    km: 26000,
    precio: 5555,
    estado: "Disponible",            // "Disponible" | "Reservada" | "Vendida"
    destacada: true,                 // true = sale primero en el catálogo
    fotos: [
      "honda-nc750x-dct-2019-1.jpg",
      "honda-nc750x-dct-2019-2.jpg",
      "honda-nc750x-dct-2019-3.jpg",
      "honda-nc750x-dct-2019-4.jpg",
      "honda-nc750x-dct-2019-5.jpg",
      "honda-nc750x-dct-2019-6.jpg",
      "honda-nc750x-dct-2019-7.jpg",
      "honda-nc750x-dct-2019-8.jpg",
      "honda-nc750x-dct-2019-9.jpg",
    ],
    // Datos rápidos (los 4 de arriba)
    cilindrada: "745 cc",
    potencia: "58 CV",
    combustible: "Gasolina",
    carnet: "A",
    // Ficha técnica completa
    especificaciones: {
      "Motor": "Bicilíndrico en línea · 4 tiempos · 745 cc · Refrigeración líquida",
      "Potencia": "58 CV a 6.750 rpm",
      "Par máximo": "69 Nm a 4.750 rpm",
      "Cambio": "Automático de doble embrague DCT de 6 velocidades, con levas para cambio manual",
      "Modos de conducción": "2",
      "Transmisión final": "Cadena",
      "Frenos": "Disco delante y detrás, con ABS",
      "Neumáticos": "120/70-17 delante · 160/60-17 detrás",
      "Hueco portacascos": "En el lugar del depósito, delante del asiento",
      "Iluminación": "LED",
      "Maletas": "Opcionales: maletas y herrajes originales",
      "ITV": "Hasta 06/2027",
      "Color": "Blanco y gris",
      "Venta": "Cambio de nombre no incluido en el precio",
      "Ubicación": "Granada",
    },
    descripcion: [
      "Honda NC750X del año 2019 con 26.000 km, con cambio automático DCT. Una de las motos más prácticas que se pueden tener: cómoda, de consumo muy bajo y con un hueco portacascos donde otras motos llevan el depósito.",
      "El bicilíndrico de 745 cc empuja con mucho par desde muy abajo y es muy fácil de llevar. El cambio DCT de doble embrague hace las marchas solo, con dos modos de conducción, y si quieres cambiar tú tienes los pulsadores para subir y bajar marchas en la piña.",
      "Diseño moderno y funcional, con iluminación LED. ITV en vigor hasta junio de 2027. Si te interesa, hay opción de llevártela con maletas y herrajes originales de Honda.",
      "Se vende por 5.555 €. El cambio de nombre no está incluido en el precio. Disponible en Granada.",
    ],
  },

  {
    slug: "piaggio-beverly-125-2011",
    marca: "Piaggio",
    modelo: "Beverly 125",
    categoria: "Scooter · Urbana",
    anio: 2011,
    km: 24600,
    precio: 1799,
    estado: "Disponible",            // "Disponible" | "Reservada" | "Vendida"
    destacada: true,                 // true = sale primero en el catálogo
    fotos: [
      "piaggio-beverly-125-2011-1.jpg",
      "piaggio-beverly-125-2011-2.jpg",
      "piaggio-beverly-125-2011-3.jpg",
      "piaggio-beverly-125-2011-4.jpg",
      "piaggio-beverly-125-2011-5.jpg",
      "piaggio-beverly-125-2011-6.jpg",
      "piaggio-beverly-125-2011-7.jpg",
      "piaggio-beverly-125-2011-8.jpg",
      "piaggio-beverly-125-2011-9.jpg",
    ],
    // Datos rápidos (los 4 de arriba)
    cilindrada: "125 cc",
    potencia: "15 CV",
    combustible: "Gasolina",
    carnet: "A1 / B + 3 años",
    // Ficha técnica completa
    especificaciones: {
      "Motor": "Monocilíndrico · 4 tiempos · 125 cc · Refrigeración líquida",
      "Cambio": "Automático CVT",
      "Mantenimiento": "Revisión de la correa de transmisión recién hecha",
      "Ruedas": "16\" delante · 14\" detrás",
      "Frenos": "Disco delante y detrás",
      "Parabrisas": "Original Piaggio",
      "Top case": "Baúl original Piaggio",
      "ITV": "En vigor",
      "Plazas": "2",
      "Color": "Blanco con asiento marrón",
      "Venta": "Cambio de nombre no incluido en el precio",
      "Ubicación": "Granada",
    },
    descripcion: [
      "Piaggio Beverly 125 del año 2011 con 24.600 km, en blanco con el asiento marrón. Un scooter de diseño estilizado y elegante, con las ruedas altas que hacen del Beverly uno de los 125 más cómodos y estables para la ciudad.",
      "Las ruedas de 16 pulgadas delante y 14 detrás le dan aplomo sobre baches y juntas del asfalto. Monocilíndrico de 125 cc con refrigeración líquida y cambio automático, y se conduce con carnet A1 o con el B y tres años de antigüedad.",
      "Tiene la revisión de la correa de transmisión recién hecha y la ITV en vigor. Lleva parabrisas frontal y baúl, los dos originales de Piaggio.",
      "Se vende por 1.799 €. El cambio de nombre no está incluido en el precio. Disponible en Granada.",
    ],
  },

  {
    slug: "honda-deauville-700-2006",
    marca: "Honda",
    modelo: "Deauville 700",
    categoria: "Turismo",
    anio: 2006,
    km: 26600,
    precio: 2850,
    estado: "Vendida",            // "Disponible" | "Reservada" | "Vendida"
    destacada: true,                 // true = sale primero en el catálogo
    fotos: [
      "honda-deauville-700-2006-1.jpg",
      "honda-deauville-700-2006-2.jpg",
      "honda-deauville-700-2006-3.jpg",
      "honda-deauville-700-2006-4.jpg",
    ],
    // Datos rápidos (los 4 de arriba)
    cilindrada: "680 cc",
    potencia: "Limitada A2 (35 kW)",
    combustible: "Gasolina",
    carnet: "A2 / A",
    // Ficha técnica completa
    especificaciones: {
      "Motor": "Bicilíndrico en V a 52° · 4 tiempos · 680 cc · Refrigeración líquida",
      "Potencia": "65 CV de origen · limitada a 35 kW para carnet A2",
      "Par máximo": "66 Nm a 6.500 rpm (de origen)",
      "Cambio": "Manual de 5 velocidades",
      "Transmisión final": "Cardán",
      "Frenos": "Doble disco delante y disco detrás con frenada combinada",
      "Neumáticos": "120/70-17 delante · 150/70-17 detrás",
      "Maletas": "Laterales integradas en la carrocería",
      "Top case": "Sí",
      "Cúpula": "Parabrisas alto",
      "Plazas": "2",
      "Color": "Negro",
      "Venta": "En gestión de venta",
      "Ubicación": "Granada",
    },
    descripcion: [
      "Honda Deauville 700 (NT700V) del año 2006 con 26.600 km. Una moto cómoda y mucho más ligera y manejable en marcha de lo que puede parecer por su tamaño. Una opción muy interesante tanto para el día a día como para hacer rutas con comodidad.",
      "Esta unidad está limitada para carnet A2. Monta el bicilíndrico en V de 680 cc de Honda, refrigerado por líquido, con cambio de cinco velocidades y transmisión final por cardán: suave, fiable y sin cadena que engrasar ni tensar.",
      "Lleva sus maletas laterales integradas en la carrocería, muy prácticas para llevar lo necesario sin añadir volumen, y además incorpora top case, así que la capacidad de carga es bastante completa. Parabrisas alto y asiento amplio para viajar dos.",
      "La moto está en gestión de venta y sale por 2.850 €, con cambio de nombre incluido. En Granada.",
    ],
  },

  {
    slug: "yamaha-xmax-125-2007",
    marca: "Yamaha",
    modelo: "XMAX 125",
    categoria: "Scooter · Urbana",
    anio: 2007,
    km: 29760,
    precio: 1500,
    estado: "Vendida",            // "Disponible" | "Reservada" | "Vendida"
    destacada: true,                 // true = sale primero en el catálogo
    fotos: [
      "yamaha-xmax-125-2007-1.jpg",
      "yamaha-xmax-125-2007-2.jpg",
      "yamaha-xmax-125-2007-3.jpg",
      "yamaha-xmax-125-2007-4.jpg",
    ],
    // Datos rápidos (los 4 de arriba)
    cilindrada: "125 cc",
    potencia: "14 CV",
    combustible: "Gasolina",
    carnet: "A1 / B + 3 años",
    // Ficha técnica completa
    especificaciones: {
      "Motor": "Monocilíndrico · 4 tiempos · 125 cc · Refrigeración líquida",
      "Potencia": "14 CV a 8.750 rpm",
      "Par máximo": "11,3 Nm",
      "Cambio": "Automático CVT",
      "Frenos": "Disco delante (267 mm) y detrás (240 mm)",
      "Neumáticos": "120/70-15 delante · 140/70-14 detrás",
      "Altura del asiento": "775 mm",
      "Depósito": "12,5 l",
      "Cúpula": "Parabrisas alto",
      "Plazas": "2",
      "Color": "Negro",
      "Garantía": "12 meses de motor",
      "Ubicación": "Granada",
    },
    descripcion: [
      "Yamaha XMAX 125 del año 2007 con 29.760 km, en negro. Uno de los scooters 125 más vendidos y con mejor fama de fiable, a un precio muy ajustado.",
      "Es una 125 de las grandes: rueda de 15 pulgadas delante y 14 detrás, frenos de disco en los dos ejes y un asiento amplio y cómodo para dos. Lleva parabrisas alto, que se agradece en invierno y en carretera.",
      "Monta el monocilíndrico de 125 cc refrigerado por líquido de Yamaha, con 14 CV y cambio automático CVT. Se conduce con carnet A1 o con el B y tres años de antigüedad, así que es una buena opción para moverse por Granada a diario sin complicarse.",
      "Se vende por 1.500 €, con cambio de nombre incluido y 12 meses de garantía de motor. Disponible en Granada.",
    ],
  },

  {
    slug: "keeway-vieste-300-xdv-2026",
    marca: "Keeway",
    modelo: "Vieste 300 XDV",
    categoria: "Scooter · Maxiscooter",
    anio: 2026,
    km: 1800,
    precio: 2499,
    estado: "Vendida",            // "Disponible" | "Reservada" | "Vendida"
    destacada: true,                 // true = sale primero en el catálogo
    fotos: [
      "keeway-vieste-300-xdv-2026-1.jpg",
      "keeway-vieste-300-xdv-2026-2.jpg",
      "keeway-vieste-300-xdv-2026-3.jpg",
      "keeway-vieste-300-xdv-2026-4.jpg",
      "keeway-vieste-300-xdv-2026-5.jpg",
      "keeway-vieste-300-xdv-2026-6.jpg",
      "keeway-vieste-300-xdv-2026-7.jpg",
    ],
    // Datos rápidos (los 4 de arriba)
    cilindrada: "278 cc",
    potencia: "25,8 CV",
    combustible: "Gasolina",
    carnet: "A2 / A",
    // Ficha técnica completa
    especificaciones: {
      "Motor": "Monocilíndrico · 4 tiempos · 278 cc · Refrigeración líquida",
      "Potencia": "25,8 CV a 8.250 rpm",
      "Par máximo": "24 Nm a 7.000 rpm",
      "Cambio": "Automático CVT",
      "Frenos": "Disco delante y detrás con ABS",
      "Pantalla": "LCD con presión de neumáticos, temperatura y nivel de combustible",
      "Neumáticos": "Mixtos de tacos · control de presión (TPMS)",
      "Arranque": "Llave de proximidad (keyless)",
      "Puños": "Calefactables",
      "Cúpula": "Ajustable",
      "Piñas": "Retroiluminadas",
      "Iluminación": "Full LED",
      "Portabultos": "Parrilla trasera",
      "Caballete": "Central",
      "Peso en vacío": "159 kg",
      "Altura del asiento": "800 mm",
      "Depósito": "13,5 l",
      "Emisiones": "Euro 5",
      "Plazas": "2",
      "Color": "Negro mate",
      "Estado": "Prácticamente nueva",
      "Garantía": "Oficial",
      "Ubicación": "Granada",
    },
    descripcion: [
      "Keeway Vieste 300 XDV del año 2026 con solo 1.800 km, en color negro. Un scooter prácticamente nuevo y con la garantía oficial de la marca todavía en vigor.",
      "Es el maxiscooter de aire aventurero de Keeway: postura erguida, manillar ancho, cúpula ajustable, neumáticos mixtos de tacos y parrilla trasera. Pensado para moverse a diario por ciudad con soltura y para salir a carretera o a algún camino de tierra sin pensárselo.",
      "Viene muy completo de serie: puños calefactables, piñas retroiluminadas, arranque sin llave, control de presión de neumáticos con la lectura en la pantalla, ABS, iluminación full LED y caballete central.",
      "Monta un monocilíndrico de 278 cc refrigerado por líquido con 25,8 CV y cambio automático CVT. Con solo 159 kg en vacío es ligero y manejable, y es apto para carnet A2.",
      "Se vende por 2.499 €, con cambio de nombre incluido y garantía oficial. Disponible en Granada.",
    ],
  },

  {
    slug: "bmw-c-400-x-2021",
    marca: "BMW",
    modelo: "C 400 X",
    categoria: "Scooter · Maxiscooter",
    anio: 2021,
    km: 62200,
    precio: 1700,
    estado: "Vendida",             // "Disponible" | "Reservada" | "Vendida"
    destacada: true,                 // true = sale primero en el catálogo
    fotos: [
      "bmw-c-400-x-2021-1.jpg",
      "bmw-c-400-x-2021-2.jpg",
      "bmw-c-400-x-2021-3.jpg",
      "bmw-c-400-x-2021-4.jpg",
      "bmw-c-400-x-2021-5.jpg",
      "bmw-c-400-x-2021-6.jpg",
      "bmw-c-400-x-2021-7.jpg",
      "bmw-c-400-x-2021-8.jpg",
      "bmw-c-400-x-2021-9.jpg",
    ],
    // Datos rápidos (los 4 de arriba)
    cilindrada: "350 cc",
    potencia: "34 CV",
    combustible: "Gasolina",
    carnet: "A2 / A",
    // Ficha técnica completa
    especificaciones: {
      "Motor": "Monocilíndrico · 4 tiempos · 350 cc · Refrigeración líquida",
      "Potencia": "34 CV (25 kW)",
      "Cambio": "Automático CVT",
      "Frenos": "ABS de serie",
      "Pantalla": "TFT a color con conectividad",
      "Maletero trasero": "Baúl con respaldo para el pasajero",
      "Hueco bajo el asiento": "BMW Flexcase, se amplía con la moto parada",
      "Cúpula": "Parabrisas",
      "Neumáticos": "120/70 R15 delante · 150/70-14 detrás",
      "Plazas": "2",
      "Emisiones": "Euro 4",
      "Peso en orden de marcha": "204 kg",
      "Primera matriculación": "19/04/2021",
      "Documentación": "Llave y libro de mantenimiento",
      "Revisión de la correa": "Pendiente · el precio está ajustado por ello",
      "Garantía": "12 meses de motor, condicionada a la revisión de la correa",
      "Ubicación": "Granada",
    },
    descripcion: [
      "BMW C 400 X del año 2021 con 62.200 km. El maxiscooter medio de BMW: cuerpo y presencia de scooter grande, motor de 350 cc con empuje de sobra para salir de la ciudad y los acabados que se le suponen a la marca.",
      "Monta un monocilíndrico de 350 cc refrigerado por líquido con 34 CV, cambio automático CVT y ABS de serie. Homologado Euro 4 y apto para carnet A2, así que vale tanto para quien empieza como para quien quiere un scooter con el que hacer kilómetros.",
      "Va con pantalla TFT a color con conectividad, parabrisas, baúl trasero con respaldo para el pasajero y el sistema Flexcase de BMW, el hueco bajo el asiento que se amplía con la moto parada para poder meter dos cascos. Se entrega con su llave y el libro de mantenimiento.",
      "Un apunte importante y por delante: le corresponde la revisión de la correa y de los componentes que entran en esa revisión, y no está hecha. Por eso el precio está claramente por debajo de lo que pide el mercado por una C 400 X de este año. La garantía de 12 meses de motor queda condicionada a que se haga esa revisión y se presente la factura.",
      "Se vende por 1.700 €, con cambio de nombre incluido. Ahora mismo está reservada. En Granada.",
    ],
  },

  {
    slug: "piaggio-beverly-300-2018",
    marca: "Piaggio",
    modelo: "Beverly 300",
    categoria: "Scooter · Maxiscooter",
    anio: 2018,
    km: 3600,
    precio: 2600,
    estado: "Vendida",            // "Disponible" | "Reservada" | "Vendida"
    destacada: true,                 // true = sale primero en el catálogo
    fotos: [
      "piaggio-beverly-300-2018-1.jpg",
      "piaggio-beverly-300-2018-2.jpg",
      "piaggio-beverly-300-2018-3.jpg",
      "piaggio-beverly-300-2018-4.jpg",
      "piaggio-beverly-300-2018-5.jpg",
    ],
    // Datos rápidos (los 4 de arriba)
    cilindrada: "278 cc",
    potencia: "22 CV",
    combustible: "Gasolina",
    carnet: "A2 / A",
    // Ficha técnica completa
    especificaciones: {
      "Motor": "Monocilíndrico · 4 tiempos · 278 cc · Refrigeración líquida",
      "Potencia": "22 CV",
      "Cambio": "Automático CVT",
      "Ruedas": "16\" delante · 14\" detrás",
      "Frenos": "Disco delante y detrás",
      "Plazas": "2",
      "Color": "Blanco",
      "Estado general": "Como nueva, con solo 3.600 km",
      "Garantía": "12 meses de motor",
      "Ubicación": "Granada",
    },
    descripcion: [
      "Piaggio Beverly 300 del año 2018 con solo 3.600 km. Una unidad que apenas se ha usado: los kilómetros hablan por sí solos y el estado general acompaña, tal y como se ve en las fotos.",
      "El Beverly es el scooter de ruedas altas de Piaggio: 16 pulgadas delante y 14 detrás. Eso es lo que le da aplomo sobre los baches, los alcorques y las juntas del asfalto de ciudad, donde un scooter de rueda pequeña va dando saltos. Postura cómoda, asiento amplio para dos y hueco bajo el asiento para el casco.",
      "Motor monocilíndrico de 278 cc refrigerado por líquido, 22 CV y cambio automático CVT. Suficiente para moverse con soltura por Granada y para salir a carretera sin agobios, y apto para carnet A2.",
      "Se vende por 2.600 €, con cambio de nombre incluido y 12 meses de garantía de motor. Disponible en Granada.",
    ],
  },

  // ⚠ FOTOS PENDIENTES: harley-davidson-sportster-1200-nightster-2010-1..4.jpg
  //   son marcadores de posición. Sobrescribe los archivos de public/img/
  //   con las fotos reales, con el MISMO nombre, y no hay que tocar nada más.
  {
    slug: "harley-davidson-sportster-1200-nightster-2010",
    marca: "Harley-Davidson",
    modelo: "Sportster 1200 Nightster",
    categoria: "Custom",
    anio: 2010,
    km: 21500,
    precio: 9250,
    estado: "Vendida",            // "Disponible" | "Reservada" | "Vendida"
    destacada: true,                 // true = sale primero en el catálogo
    fotos: [
      "harley-davidson-sportster-1200-nightster-2010-1.jpeg",
      "harley-davidson-sportster-1200-nightster-2010-2.jpeg",
      "harley-davidson-sportster-1200-nightster-2010-3.jpeg",
      "harley-davidson-sportster-1200-nightster-2010-4.jpeg",
    ],
    // Datos rápidos (los 4 de arriba)
    cilindrada: "1.202 cc",
    potencia: "68 CV",
    combustible: "Gasolina",
    carnet: "A",
    // Ficha técnica completa
    especificaciones: {
      "Versión": "XL 1200N Nightster",
      "Motor": "Evolution V-Twin a 45° · 1.202 cc · Refrigeración por aire",
      "Potencia": "68 CV (aprox.) a 5.750 rpm",
      "Par máximo": "107 Nm a 4.000 rpm",
      "Diámetro × carrera": "88,9 × 96,8 mm",
      "Relación de compresión": "9,7:1",
      "Alimentación": "Inyección electrónica secuencial (ESPFI)",
      "Cambio": "Manual · 5 velocidades",
      "Transmisión final": "Correa dentada",
      "Chasis": "Tubular de acero · Motor anclado con silentblocks",
      "Suspensiones": "Horquilla telescópica delante · Dos amortiguadores rebajados detrás",
      "Frenos": "Disco de 292 mm delante · Disco de 292 mm detrás",
      "Neumáticos": "100/90-19 delante · 150/80-16 detrás",
      "Altura del asiento": "643 mm (en orden de marcha)",
      "Distancia entre ejes": "1.524 mm",
      "Depósito": "12,5 litros",
      "Peso en seco": "247 kg",
      "Detalles Nightster": "Motor y acabados en negro · Guardabarros trasero recortado · Portamatrículas lateral",
      "Revisión": "Hecha hace 2.000 km",
      "Manillar": "Custom",
      "Espejos": "Custom",
      "Filtros": "Custom",
      "Escape": "Custom",
      "Faros": "Custom",
      "Estado general": "Muy cuidada",
      "Garantía": "12 meses",
      "Ubicación": "Granada",
    },
    descripcion: [
      "Harley-Davidson Sportster 1200 Nightster (XL 1200N) del año 2010 con 21.500 km, una unidad muy cuidada y con una presencia que se nota nada más verla. De esas motos que entran por los ojos y que, cuando las arrancas, todavía convencen más.",
      "La Nightster es la Sportster más oscura y desnuda de la familia: motor y acabados en negro, guardabarros trasero recortado, portamatrículas lateral y suspensión trasera rebajada, con el asiento a solo 643 mm del suelo. Se apoyan los dos pies en el suelo sin esfuerzo, algo que se agradece en una moto de este tamaño.",
      "Además va cargada de extras: manillar custom, espejos, filtros, escape y faros, junto a otros detalles que le dan un aspecto muy trabajado y un sonido espectacular. Tiene la revisión hecha hace solo 2.000 km, así que está lista para rodar.",
      "Mecánicamente monta el bicilíndrico en V a 45° Evolution de 1.202 cc refrigerado por aire, con inyección electrónica, unos 68 CV y 107 Nm de par a 4.000 rpm, cambio manual de cinco velocidades y transmisión final por correa. Rueda de 19 pulgadas delante, freno de disco de 292 mm en ambos ejes y empuje de sobra desde abajo, con el carácter típico de una Harley.",
      "Se vende por 9.250 €, con cambio de nombre incluido y 12 meses de garantía. Disponible en Granada.",
    ],
  },

  // ⚠ FOTOS PENDIENTES: zontes-368k-2025-1..7.jpg son marcadores de
  //   posición. Sobrescribe los archivos de public/img/ con las fotos
  //   reales, con el MISMO nombre, y no hay que tocar nada más aquí.
  {
    slug: "zontes-368k-2025",
    marca: "Zontes",
    modelo: "368K",
    categoria: "Scooter · Maxiscooter",
    anio: 2025,
    km: 2500,
    precio: 4150,
    estado: "Vendida",            // "Disponible" | "Reservada" | "Vendida"
    destacada: true,                 // true = sale primero en el catálogo
    fotos: [
      "zontes-368k-2025-1.png",
      "zontes-368k-2025-2.jpeg",
      "zontes-368k-2025-3.jpeg",
      "zontes-368k-2025-4.jpeg",
      "zontes-368k-2025-5.jpeg",
      "zontes-368k-2025-6.jpeg",
      "zontes-368k-2025-7.jpeg",
    ],
    // Datos rápidos (los 4 de arriba)
    cilindrada: "368 cc",
    potencia: "38,8 CV",
    combustible: "Gasolina",
    carnet: "A2 / A",
    // Ficha técnica completa
    especificaciones: {
      "Motor": "368 cc · 4 tiempos",
      "Potencia": "38,8 CV",
      "Par máximo": "40 Nm",
      "Cambio": "Automático CVT",
      "Frenos": "ABS + control de tracción",
      "Modos de conducción": "Dos",
      "Pantalla": "TFT de 6,75\" con conectividad y mirroring",
      "Cámaras": "Delantera y trasera",
      "Neumáticos": "Control de presión y temperatura (TPMS)",
      "Arranque": "Keyless · dos llaves y pulsera",
      "Puños": "Calefactables",
      "Cúpula": "Regulable eléctricamente",
      "Piñas": "Retroiluminadas",
      "Iluminación": "Full LED",
      "Tomas de corriente": "USB y USB-C",
      "Cierre centralizado": "Asiento, guanteras y depósito",
      "Paramanos": "Sí",
      "Hueco bajo el asiento": "Para dos cascos integrales",
      "Estado": "Prácticamente nueva",
      "Garantía": "Oficial",
      "Ubicación": "Granada",
    },
    descripcion: [
      "Zontes 368K del año 2025 con solo 2.500 km, una unidad prácticamente nueva. Un maxiscooter equipado hasta arriba y con uno de los niveles de equipamiento más completos de su categoría.",
      "Lleva puños calefactables, cúpula regulable eléctricamente, sistema keyless con dos llaves y pulsera, piñas retroiluminadas y pantalla TFT de 6,75\" con conectividad y mirroring. Suma también cámara delantera y trasera, control de presión y temperatura de neumáticos, control de tracción y ABS, dos modos de conducción, iluminación full LED, tomas USB y USB-C, cierre centralizado de asiento, guanteras y depósito, paramanos y un gran hueco bajo el asiento con capacidad para dos cascos integrales.",
      "Su motor de 368 cc desarrolla 38,8 CV y 40 Nm, unas prestaciones más que sobradas tanto para ciudad como para carretera. Una de esas motos en las que cuesta encontrar algo que le falte.",
      "Se vende por 4.150 €, con cambio de nombre incluido y garantía oficial. Disponible en Granada.",
    ],
  },

  {
    slug: "piaggio-medley-125-2020",
    marca: "Piaggio",
    modelo: "Medley 125",
    categoria: "Scooter · Urbana",
    anio: 2020,
    km: 15463,
    precio: 2200,
    estado: "Vendida",            // "Disponible" | "Reservada" | "Vendida"
    destacada: true,                 // true = sale primero en el catálogo
    fotos: [
      "piaggio-medley-125-2020-1.jpg",
      "piaggio-medley-125-2020-2.jpg",
      "piaggio-medley-125-2020-3.jpg",
      "piaggio-medley-125-2020-4.jpg",
      "piaggio-medley-125-2020-5.jpg",
      "piaggio-medley-125-2020-6.jpg",
      "piaggio-medley-125-2020-7.jpg",
      "piaggio-medley-125-2020-8.jpg",
    ],
    // Datos rápidos (los 4 de arriba)
    cilindrada: "125 cc",
    potencia: "14,75 CV",
    combustible: "Gasolina",
    carnet: "A1 / B + 3 años",
    // Ficha técnica completa
    especificaciones: {
      "Motor": "Monocilíndrico · 4 tiempos · Refrigeración líquida",
      "Cambio": "Automático CVT",
      "ABS": "Bosch de doble canal",
      "Propietarios": "Una sola propietaria",
      "Revisión": "Recién hecha",
      "Estado general": "Muy buen estado",
      "Color": "Blanco · tapicería marrón",
      "Garantía": "12 meses",
      "Ubicación": "Granada",
    },
    descripcion: [
      "Piaggio Medley 125 del año 2020 con 15.463 km, en muy buen estado y con una sola propietaria. Una scooter de rueda alta ideal para el día a día, cómoda y práctica, con un plus de estilo gracias a su tapicería y detalles en marrón.",
      "La moto está recién revisada y lista para usar. Monta motor monocilíndrico de 4 tiempos con refrigeración líquida, cambio automático CVT y ABS Bosch de doble canal, un conjunto fiable y muy fácil de conducir.",
      "Se vende por 2.200 €, con cambio de nombre incluido y un año de garantía. Disponible en Granada.",
    ],
  },

  {
    slug: "yamaha-tricity-300",
    marca: "Yamaha",
    modelo: "Tricity 300",
    categoria: "Scooter · Triciclo",
    anio: 2020,
    km: 36395,
    precio: 4250,
    estado: "Vendida",            // "Disponible" | "Reservada" | "Vendida"
    destacada: true,                 // true = sale primero en el catálogo
    fotos: [
      "yamaha-tricity-300-1.jpg",
      "yamaha-tricity-300-2.jpg",
      "yamaha-tricity-300-3.jpg",
      "yamaha-tricity-300-4.jpg",
      "yamaha-tricity-300-5.jpg",
    ],
    // Datos rápidos (los 4 de arriba)
    cilindrada: "300 cc",
    potencia: "27,6 CV",
    combustible: "Gasolina",
    carnet: "B",
    // Ficha técnica completa
    especificaciones: {
      "Motor": "Monocilíndrico · 4 tiempos",
      "Cambio": "Automático CVT",
      "Sistema delantero": "Doble rueda delantera",
      "Freno de estacionamiento": "Sí",
      "Bloqueo de dirección": "Sí",
      "Top case": "Original Yamaha",
      "Color": "A consultar",
      "Ubicación": "Granada",
    },
    descripcion: [
      "Yamaha Tricity 300 del año 2020 con 36.395 km, en muy buenas condiciones y con solo dos propietarios. Una opción muy interesante para quien busca algo más que una 125 pero quiere seguir conduciendo con carnet B.",
      "Cuenta con freno de estacionamiento, sistema de bloqueo de dirección para evitar que la moto se vuelque al dejarla parada y top case original de Yamaha, detalles que suman comodidad y practicidad en el uso diario.",
      "Se vende por 4.250 €, con cambio de nombre incluido y 12 meses de garantía. Disponible en Granada.",
    ],
  },
  
  {
    slug: "yamaha-tmax-530-sx-2017",
    marca: "Yamaha",
    modelo: "TMAX 530 SX",
    categoria: "Scooter · Deportivo",
    anio: 2017,
    km: 21700,
    precio: 7900,
    estado: "Vendida",            // "Disponible" | "Reservada" | "Vendida"
    destacada: true,                 // true = sale primero en el catálogo
    fotos: [
      "yamaha-tmax-530-sx-2017-1.jpg",
      "yamaha-tmax-530-sx-2017-2.jpg",
      "yamaha-tmax-530-sx-2017-3.jpg",
      "yamaha-tmax-530-sx-2017-4.jpg",
      "yamaha-tmax-530-sx-2017-5.jpg",
      "yamaha-tmax-530-sx-2017-6.jpg",
    ],
    // Datos rápidos (los 4 de arriba)
    cilindrada: "530 cc",
    potencia: "46 CV",
    combustible: "Gasolina",
    carnet: "A2 / A",
    // Ficha técnica completa
    especificaciones: {
      "Motor": "Bicilíndrico · 4 tiempos",
      "Cambio": "Automático CVT",
      "Revisión": "20.000 km hecha",
      "Mantenimiento": "Correa, aceite y servicio con productos originales",
      "Asiento": "Gel",
      "Llaves": "2",
      "Garantía": "12 meses",
      "Ubicación": "Granada",
    },
    descripcion: [
      "Yamaha TMAX 530 SX del año 2017, con 21.700 km, en muy buen estado general. Se trata de una unidad de mi propiedad, muy cuidada y mantenida como es debido.",
      "Tiene hecha la revisión de los 20.000 km, incluyendo correa, aceite y el mantenimiento correspondiente, todo realizado con productos originales. Además, cuenta con asiento de gel y se entrega con dos llaves.",
      "Se vende por 7.900 €, con cambio de nombre incluido y 12 meses de garantía. Disponible en Granada.",
    ],
  },
  {
    slug: "cfmoto-nk-125-2025",
    marca: "CFMoto",
    modelo: "NK 125",
    categoria: "Naked",
    anio: 2025,
    km: 600,
    precio: 2750,
    estado: "Vendida",            // "Disponible" | "Reservada" | "Vendida"
    destacada: true,                 // true = sale primero en el catálogo
    fotos: [
      "cfmoto-nk-125-2025-1.jpg",
      "cfmoto-nk-125-2025-2.jpg",
      "cfmoto-nk-125-2025-3.jpg",
    ],
    // Datos rápidos (los 4 de arriba)
    cilindrada: "125 cc",
    potencia: "15 CV",
    combustible: "Gasolina",
    carnet: "A1 / B + 3 años",
    // Ficha técnica completa
    especificaciones: {
      "ABS": "Doble canal",
      "Pantalla": "TFT",
      "Conectividad": "Móvil / navegación",
      "Estado": "Prácticamente nueva",
      "Garantía": "Oficial",
      "Ubicación": "Granada",
    },
    descripcion: [
      "CFMoto NK 125 del año 2025 con solo 600 km, una unidad prácticamente nueva y aún sin el rodaje completado. Una naked 125 muy actual, con un diseño moderno y un nivel de equipamiento muy por encima de lo habitual en su categoría.",
      "Cuenta con doble sistema ABS, tanto delante como detrás, además de pantalla TFT con conectividad para el móvil. A través de la aplicación de CFMoto se puede mostrar el navegador directamente en pantalla, algo especialmente útil para el uso diario.",
      "Se vende por 2.750 €, con cambio de nombre incluido y garantía oficial. Disponible en Granada.",
    ],
  },

  {
    slug: "honda-sh-125-2019",
    marca: "Honda",
    modelo: "SH 125",
    categoria: "Scooter · Urbana",
    anio: 2019,
    km: 35500,
    precio: 2499,
    estado: "Vendida",            // "Disponible" | "Reservada" | "Vendida"
    destacada: true,
    fotos: [
      "honda-sh-125-2019-1.jpg",
      "honda-sh-125-2019-2.jpg",
      "honda-sh-125-2019-3.jpg",
      "honda-sh-125-2019-4.jpg",
      "honda-sh-125-2019-5.jpg",
    ],
    // Datos rápidos
    cilindrada: "125 cc",
    potencia: "13 CV",
    combustible: "Gasolina",
    carnet: "A1 / B + 3 años",
    // Ficha técnica completa
    especificaciones: {
      "Motor": "Monocilíndrico · 4 tiempos",
      "Cambio": "Automático CVT",
      "Revisión": "Hecha",
      "Mantenimiento": "Con componentes originales de Honda",
      "Estado general": "Muy buen estado",
      "Color": "A consultar",
      "Ubicación": "Granada",
    },
    descripcion: [
      "Honda SH 125 del año 2019 con 35.500 km, una scooter muy práctica para el día a día, cómoda, ágil y perfecta para moverse por ciudad.",
      "La moto se entrega revisada y con todo original de Honda, algo que siempre suma a la hora de valorar una unidad bien cuidada y mantenida.",
      "Una opción muy interesante para quien busque una scooter fiable, bien mantenida y lista para usar. Disponible por 2.499 € en Granada.",
    ],
  },

  // ══════════════════════════════════════════════════════════
  //  MOTOS PARA REPARAR  (seccion: "reparacion")
  // ----------------------------------------------------------
  //  Aparecen solo en /motos-para-reparar-granada/, con el aviso
  //  de venta sin garantía y la lista de desperfectos.
  //
  //  ⚠ PENDIENTE ANTES DE PUBLICAR EN PRODUCCIÓN:
  //    Las FOTOS son marcadores de posición: sobrescribe los
  //    archivos de public/img/ con las reales, con el MISMO
  //    nombre, y ya está.
  //
  //  Las especificaciones técnicas son las de catálogo de cada
  //  modelo y año. Si alguna unidad lleva algo distinto (otros
  //  neumáticos, otro escape…), corrígelo en su bloque.
  // ══════════════════════════════════════════════════════════

  {
    slug: "piaggio-beverly-125-2017",
    marca: "Piaggio",
    modelo: "Beverly 125",
    categoria: "Scooter · Proyecto",
    anio: 2017,
    km: 44878,
    precio: 1050,
    estado: "Disponible",
    destacada: false,
    seccion: "reparacion",
    fotos: [
      "piaggio-beverly-125-2017-1.PNG",
      "piaggio-beverly-125-2017-2.PNG",
      "piaggio-beverly-125-2017-3.PNG",
      "piaggio-beverly-125-2017-4.PNG",
      "piaggio-beverly-125-2017-5.PNG",
    ],
    cilindrada: "125 cc",
    potencia: "15 CV",
    combustible: "Gasolina",
    carnet: "A1 / B + 3 años",
    imperfecciones: [
      "Cuerpo de mariposa averiado: necesita reparación o sustitución",
    ],
    especificaciones: {
      "Motor": "Monocilíndrico · 4 tiempos · Refrigeración líquida",
      "Potencia": "15 CV a 9.250 rpm",
      "Alimentación": "Inyección electrónica",
      "Cambio": "Automático CVT",
      "Frenos": "Disco de 300 mm delante · Disco de 240 mm detrás",
      "Neumáticos": "110/70-16 delante · 140/70-14 detrás",
      "Depósito": "10 litros",
      "Peso": "163 kg",
      "Arranca y rueda": "Sí",
      "ITV": "En vigor",
      "Estado general": "Para reparar",
      "Ubicación": "Granada",
    },
    descripcion: [
      "Piaggio Beverly 125 del año 2017 con 44.878 km, una scooter de rueda alta muy cómoda para el día a día que se vende como proyecto: necesita reparar el cuerpo de mariposa.",
      "Por lo demás es una Beverly de las de siempre: monocilíndrico de 124 cc refrigerado por líquido con inyección electrónica y 15 CV, rueda alta de 16 pulgadas delante, freno de disco en los dos ejes y una postura de conducción muy cómoda. Arranca, rueda y tiene la ITV en vigor.",
      "Se vende tal cual, con esa reparación por delante y sin garantía, a un precio muy por debajo del de una Beverly lista para circular. Buena opción para quien pueda resolver la mariposa por su cuenta.",
    ],
  },

  {
    slug: "piaggio-beverly-400-2007",
    marca: "Piaggio",
    modelo: "Beverly 400 ie",
    categoria: "Scooter · Proyecto",
    anio: 2007,
    km: 46172,
    precio: 600,
    estado: "Disponible",
    destacada: false,
    seccion: "reparacion",
    fotos: [
      "piaggio-beverly-400-2007-1.PNG",
      "piaggio-beverly-400-2007-2.PNG",
      "piaggio-beverly-400-2007-3.PNG",
      "piaggio-beverly-400-2007-4.PNG",
      "piaggio-beverly-400-2007-5.PNG",
    ],
    cilindrada: "400 cc",
    potencia: "34 CV",
    combustible: "Gasolina",
    carnet: "A2 / A",
    imperfecciones: [
      "Pérdida de aceite por la tapa de balancines",
      "Plásticos y carenados en estado regular, con roces y marcas de uso",
    ],
    especificaciones: {
      "Motor": "Monocilíndrico · 4 tiempos · 4 válvulas · Refrigeración líquida",
      "Potencia": "34 CV",
      "Par máximo": "37,5 Nm (3,83 kgm)",
      "Alimentación": "Inyección electrónica",
      "Cambio": "Automático CVT",
      "Chasis": "Doble cuna multitubular de acero",
      "Frenos": "Disco de 300 mm delante · Disco de 240 mm detrás",
      "Neumáticos": "120/70-16 delante · 150/70-14 detrás",
      "Depósito": "13,2 litros",
      "Peso en seco": "185 kg",
      "Arranca y rueda": "Sí · en funcionamiento",
      "ITV": "En vigor",
      "Estado general": "Para reparar",
      "Ubicación": "Granada",
    },
    descripcion: [
      "Piaggio Beverly 400 ie del año 2007 con 46.172 km. Está en funcionamiento y con la ITV en vigor, pero pierde aceite por la tapa de balancines, así que se vende como proyecto.",
      "Mecánicamente es un maxiscooter con fondo de sobra: monocilíndrico de 399 cc con cuatro válvulas, refrigeración líquida e inyección, 34 CV y 37,5 Nm de par, sobre chasis de doble cuna de acero y con freno de disco en ambos ejes. De los que se comen la carretera sin despeinarse.",
      "La estética acompaña a los años que tiene: los plásticos están regular, con roces y marcas de uso. Nada de eso afecta a cómo se mueve, pero conviene saberlo antes de venir a verla.",
      "Un maxiscooter de rueda alta por muy poco dinero, para quien se maneje con una junta de tapa de balancines y quiera dejarlo fino. Se vende tal cual y sin garantía.",
    ],
  },

  {
    slug: "kymco-people-s-250-2008",
    marca: "Kymco",
    modelo: "People S 250",
    categoria: "Scooter · Proyecto",
    anio: 2008,
    km: 22700,
    precio: 550,
    estado: "Vendida",            // "Disponible" | "Reservada" | "Vendida"
    destacada: false,
    seccion: "reparacion",
    fotos: [
      "kymco-people-s-250-2008-1.PNG",
      "kymco-people-s-250-2008-2.PNG",
      "kymco-people-s-250-2008-3.PNG",
      "kymco-people-s-250-2008-4.PNG",
      "kymco-people-s-250-2008-5.PNG",
    ],
    cilindrada: "250 cc",
    potencia: "19,6 CV",
    combustible: "Gasolina",
    carnet: "A2 / A",
    imperfecciones: [
      "Pendiente la revisión de los 20.000 km: correa de transmisión sin hacer",
    ],
    especificaciones: {
      "Motor": "Monocilíndrico · 4 tiempos · SOHC · Refrigeración líquida",
      "Potencia": "19,6 CV a 7.250 rpm",
      "Par máximo": "19,6 Nm a 6.500 rpm",
      "Cambio": "Automático CVT",
      "Arranque": "Eléctrico",
      "Frenos": "Disco delante y detrás",
      "Neumáticos": "110/70-16 delante · 140/70-16 detrás",
      "Llantas": "16 pulgadas · Aleación de cinco radios",
      "Arranca y rueda": "Sí · en funcionamiento",
      "ITV": "En vigor",
      "Estado general": "Para reparar",
      "Ubicación": "Granada",
    },
    descripcion: [
      "Kymco People S 250 del año 2008 con solo 22.700 km, muy pocos para su edad. Arranca, rueda y tiene la ITV en vigor, pero se vende como proyecto porque le falta la revisión de los 20.000 km: la correa de transmisión está sin hacer y toca cambiarla.",
      "La People S es una scooter de rueda alta de las prácticas: monocilíndrico de 249 cc refrigerado por líquido con 19,6 CV, freno de disco delante y detrás y llantas de 16 pulgadas en los dos ejes, que es lo que le da ese aplomo tan bueno sobre asfalto en mal estado.",
      "Se vende tal cual, con esa revisión pendiente y sin garantía. Para quien sepa hacerse el conjunto de la transmisión, es mucha moto por muy poco dinero.",
    ],
  },

  // ── Plantilla para añadir otra moto para reparar ────────────
  //  Copia el bloque de abajo, quita las barras /* */ y rellena.
  /*
  {
    slug: "marca-modelo-anio-para-reparar",   // parte de la URL: minúsculas y guiones
    marca: "Honda",
    modelo: "CBF 125",
    categoria: "Naked · Proyecto",            // "Scooter · Proyecto", "Trail · Proyecto"…
    anio: 2012,
    km: 48200,
    precio: 750,
    estado: "Disponible",                     // "Disponible" | "Reservada" | "Vendida"
    destacada: false,
    seccion: "reparacion",                    // ← la manda a /motos-para-reparar-granada/
    fotos: [
      "honda-cbf-125-2012-1.jpg",             // van en public/img/ ; la 1ª es la principal
      "honda-cbf-125-2012-2.jpg",
    ],
    cilindrada: "125 cc",
    potencia: "11 CV",
    combustible: "Gasolina",
    carnet: "A1 / B + 3 años",
    // Lo que hay que arreglar. Obligatorio: al menos uno.
    // Sé concreto: es lo que hace honesto el anuncio y evita sorpresas.
    imperfecciones: [
      "Arranca y rueda, pero le cuesta arrancar en frío",
      "Carenado lateral derecho rayado",
      "Neumático trasero al límite del dibujo",
    ],
    especificaciones: {
      "Motor": "Monocilíndrico · 4 tiempos",
      "Cambio": "Manual · 5 velocidades",
      "Arranca y rueda": "Sí",                // o "No · se entrega parada"
      "Documentación": "En regla · ITV caducada",
      "Estado general": "Para reparar",
      "Ubicación": "Granada",
    },
    descripcion: [
      "Primer párrafo: qué moto es, año, kilómetros y por qué se vende como proyecto.",
      "Segundo párrafo: el detalle de lo que falla y de lo que está bien.",
      "Tercer párrafo: se vende tal cual, sin garantía, y a quién le puede encajar.",
    ],
  },
  */
];

// --- Secciones de la web -------------------------------------
// Una moto pertenece a la sección "reparacion" solo si lo dice
// expresamente; el resto son venta normal (revisadas). La garantía
// y la transferencia dependen de cada moto: ver más abajo.
export const esReparacion = (m) => m.seccion === "reparacion";

// Lo que incluye la venta de cada moto. La ficha solo lo promete
// cuando es verdad: garantía si la moto tiene la línea "Garantía" en
// sus especificaciones, y transferencia si transferenciaIncluida es true.
export const tieneGarantia = (m) => !esReparacion(m) && Boolean(m.especificaciones?.["Garantía"]);
export const tieneTransferencia = (m) => !esReparacion(m) && m.transferenciaIncluida === true;

// "Garantía y transferencia incluidas", "Garantía incluida",
// "Transferencia incluida" o "" si no incluye ninguna de las dos.
export const textoIncluye = (m) => {
  const g = tieneGarantia(m), t = tieneTransferencia(m);
  return g && t ? "Garantía y transferencia incluidas"
    : g ? "Garantía incluida"
    : t ? "Transferencia incluida"
    : "";
};

// Motos de venta normal: catálogo, home y landings de categoría.
export const motosVenta = motos.filter((m) => !esReparacion(m));

// Motos para reparar: solo /motos-para-reparar-granada/.
export const motosReparacion = motos.filter(esReparacion);

// --- Utilidades internas (no necesitas tocar esto) ---
// Inserta puntos de miles a la española: 6900 -> "6.900"
const miles = (n) => String(n).replace(/\B(?=(\d{3})+(?!\d))/g, ".");
export const formatPrecio = (n) => miles(n) + " €";
export const formatKm = (n) => miles(n) + " km";
