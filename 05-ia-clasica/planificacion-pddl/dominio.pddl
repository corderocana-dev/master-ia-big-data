(define (domain ruta)
  (:requirements :strips)
  (:predicates 
    (Estancia ?e)        ;; Representa una habitación
    (En ?e)              ;; Representa dónde se encuentra el robot
    (Conectada ?e1 ?e2)  ;; Representa la conexión entre dos estancias
  )

  ;; Acción para desplazarse entre habitaciones conectadas 
  (:action mover
    :parameters (?de ?a)
    :precondition (and (En ?de) (Conectada ?de ?a))
    :effect (and (not (En ?de)) (En ?a))
  )
)

