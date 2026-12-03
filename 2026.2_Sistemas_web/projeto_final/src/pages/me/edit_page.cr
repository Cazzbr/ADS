class Me::EditPage < MainLayout
  needs operation : UpdateUserName

  def content
    h1 "Editar seu nome"
    render_save_form(@operation)
  end

  private def render_save_form(op)
    form_for Me::Update do
      save_fields(op)
      div class: "form-actions" do
        submit "Salvar", flow_id: "save-button"
        link "Cancelar", to: Me::Show, class: "button-secondary"
      end
    end
  end

  private def save_fields(op)
    mount Shared::Field, attribute: op.name, label_text: "Nome", &.text_input(autofocus: "true")
  end
end
