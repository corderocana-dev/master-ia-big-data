(define (problem caso1-recibidor-cocina)
  (:domain ruta)
  (:objects Habitacion1 Habitacion2 Aseo Pasillo Recibidor Salon Cocina)
  (:init
    (Estancia Habitacion1) (Estancia Habitacion2) (Estancia Aseo)
    (Estancia Pasillo) (Estancia Recibidor) (Estancia Salon) (Estancia Cocina)
    ;; Conexiones basadas en las puertas del plano 
    (Conectada Habitacion1 Pasillo) (Conectada Pasillo Habitacion1)
    (Conectada Habitacion2 Pasillo) (Conectada Pasillo Habitacion2)
    (Conectada Aseo Pasillo) (Conectada Pasillo Aseo)
    (Conectada Recibidor Pasillo) (Conectada Pasillo Recibidor)
    (Conectada Recibidor Salon) (Conectada Salon Recibidor)
    (Conectada Salon Pasillo) (Conectada Pasillo Salon)
    (Conectada Salon Cocina) (Conectada Cocina Salon)
    (Conectada Cocina Pasillo) (Conectada Pasillo Cocina)
    (En Recibidor) ;; Estado inicial 
  )
  (:goal (En Cocina)) ;; Estado objetivo 
)