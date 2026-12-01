class Folders::EditPage < MainLayout
  needs operation : SaveFolder
  needs folder : Folder

  def content
    h1 "Editar pasta"
    render_save_form(@operation)
  end

  private def render_save_form(op)
    form_for Folders::Update.with(@folder.id) do
      save_fields(op)
      div class: "form-actions" do
        submit "Salvar", flow_id: "save-button"
        link "Cancelar", to: Folders::Index, class: "button-secondary"
      end
    end
  end

  private def save_fields(op)
    mount Shared::Field, attribute: op.name, label_text: "Pasta", &.text_input(autofocus: "true")
  end
end
