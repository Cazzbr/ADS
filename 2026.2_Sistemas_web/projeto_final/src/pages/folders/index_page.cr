class Folders::IndexPage < MainLayout
  needs folders : FolderQuery
  needs operation : SaveFolder

  def content
    h1 "Minhas pastas"
    render_form(@operation)
    render_folders
  end

  private def render_form(op)
    form_for Folders::Create do
      mount Shared::Field, attribute: op.name, label_text: "Nova pasta", &.text_input
      submit "Criar pasta"
    end
  end

  private def render_folders
    ul do
      @folders.each do |folder|
        li class: "folder-item" do
          span folder.name, class: "folder-name"
          div class: "folder-actions" do
            link "Renomear", to: Folders::Edit.with(folder.id)
            link "Excluir", to: Folders::Delete.with(folder.id), data_confirm: "Excluir a pasta #{folder.name}?"
          end
        end
      end
    end
  end
end
