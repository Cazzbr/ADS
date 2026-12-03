abstract class AuthLayout
  include Lucky::HTMLPage

  abstract def content
  abstract def page_title

  # The default page title. It is passed to `Shared::LayoutHead`.
  #
  # Add a `page_title` method to pages to override it. You can also remove
  # This method so every page is required to have its own page title.
  def page_title
    "Baú"
  end

  def render
    html_doctype

    html lang: "pt-BR" do
      mount Shared::LayoutHead, page_title: page_title

      body do
        mount Shared::TopBar, current_user: nil
        main class: "container container-narrow" do
          mount Shared::FlashMessages, context.flash
          content
        end
      end
    end
  end
end
