"""Adaptador de la prueba local para Ansible anterior a 2.22."""

from ansible.module_utils.common.parameters import sanitize_keys


class FilterModule:
    def filters(self):
        return {"netagent_sanear_claves_prueba": self.sanear_claves}

    @staticmethod
    def sanear_claves(resultado, secreto):
        # Materializa solo las claves bajo prueba. Ansible 2.20 entrega
        # contenedores diferidos que sanitize_keys no puede reconstruir.
        claves = sanitize_keys(dict.fromkeys(resultado), {secreto})
        return dict(zip(claves, resultado.values(), strict=True))
