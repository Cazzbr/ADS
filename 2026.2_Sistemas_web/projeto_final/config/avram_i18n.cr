struct PtBrI18n < Avram::I18nBackend
  def get(key : String | Symbol) : String
    {
      validate_acceptance_of:      "Deve ser aceito",
      validate_at_most_one_filled: "Deve ser vazio",
      validate_confirmation_of:    "Não confere",
      validate_exact_size_of:      "Deve ter exatamente %d caracteres",
      validate_exactly_one_filled: "Deve ser preenchido pelo menos um",
      validate_format_of:          "É inválido",
      validate_inclusion_of:       "Não está incluso na lista",
      validate_max_size_of:        "Não deve ter mais de %d caracteres",
      validate_min_size_of:        "Deve ter pelo menos %d caracteres",
      validate_numeric_max:        "Não pode ser maior de %s",
      validate_numeric_min:        "Deve ser pelo menos %s",
      validate_numeric_nil:        "Não pode ser nulo",
      validate_required:           "Campo obrigatório",
      validate_uniqueness_of:      "Já está em uso",
      validate_url_format:         "Deve ser uma URL válida começando com %s",
    }[key]
  end
end
