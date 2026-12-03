class SharedWithMe::IndexPage < MainLayout
  needs files : StoredFileQuery

  def content
    h1 "Arquivos compartilhados comigo"
    render_shares
  end

  private def render_shares
    if @files.none?
      para "Nenhum arquivo compartilhado com você", class: "empty"
    else
      ul class: "item-list" do
        @files.each do |file|
          li class: "item item-file" do
            link file.name, to: StoredFiles::Download.with(file.id), class: "item-name"
            span file.size_bytes.humanize_bytes, class: "item-meta"
            span "de #{file.owner.name}", class: "item-meta"
          end
        end
      end
    end
  end
end
