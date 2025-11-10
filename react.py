import argparse
import os

parser = argparse.ArgumentParser(
  prog="React CLI Tooling",
  description="Unifies React components generation"
)

# CLI arguments
parser.add_argument('command', help="Specifies the executed command: create (c), rename (r)")
parser.add_argument('name', help="Specifies the name of component")
parser.add_argument('path', default="./src/shared/components", help='Specifies the relative component location. Default: "./src/shared/components"')

# optional parameters for create command
parser.add_argument('-l', '--lang', choices=[ 'js', 'ts' ], default="ts", help="Choose the language: JavaScript or TypeScript (default)")
parser.add_argument('-s', '--styles', choices=[ 'css', 'scss' ], default="css", help="Choose styles language: CSS (default) or SCSS")
parser.add_argument('-v', '--styles-variant', choices=[ 'plain', 'modules' ], default="modules", help="Choose if you want to use Plain CSS or CSS Modules")

# for rename command
parser.add_argument('new_name', default="", nargs="?", help='Specifies new component name')

# constants
template_directory = 'C:/templates/react'

# placeholders
component_name_placeholder = '{{COMPONENT_NAME}}'
component_imports_placeholder = '{{COMPONENT_IMPORTS}}'
component_css_class_placeholder = '{{COMPONENT_CSS_CLASS}}'

args = parser.parse_args()

# define entry point
def main():
  command = str(args.command).lower()

  if (command == 'create' or command == 'c'):
    return create()
  elif (command == 'rename' or command == 'r'):
    return rename()

  else:
    return print_red('Invalid command')

# commands
def create():
  name = str(args.name)
  path = str(args.path)
  lang = str(args.lang).lower()
  styles = str(args.styles).lower()
  styles_variant = str(args.styles_variant).lower()

  component_directory_location = concat_paths(os.getcwd(), get_component_dir(name, path))
  if (os.path.isdir(component_directory_location) and not is_folder_empty(component_directory_location)):
    return print_yellow('This component already exists')
  
  create_component_dir(name, path)

  create_index_file(name, path, lang)
  create_component_file(name, path, lang, styles, styles_variant)
  create_styles_file(name, path, styles, styles_variant)

  print_green(f'Component {name} is created')

def rename():
  name = str(args.name)
  path = str(args.path)
  new_name = str(args.new_name)

  component_directory = concat_paths(os.getcwd(), get_component_dir(name, path))
  if (not os.path.isdir(component_directory)):
    return print_red('The path is incorrect')
  
  new_component_directory = concat_paths(os.getcwd(), get_component_dir(new_name, path))
  if (os.path.isdir(new_component_directory)):
    return print_yellow('The new name is already taken')
  
  if (not len(new_name)):
    return print_yellow('A new name is not provided')
  
  update_index_file(name, path, new_name)
  update_component_file(name, path, new_name)
  update_styles_file(name, path, new_name)

  rename_component_dir(name, path, new_name)

  print_green(f'Component {name} is renamed to {new_name}')

# tasks
def create_component_dir(name, path):
  component_directory = get_component_dir(name, path)

  try:
    create_folder(concat_paths(os.getcwd(), component_directory))
  except:
    return print_red(f'Cannot create folder: {component_directory}')

def create_index_file(name, path, lang):
  index_file_name = get_index_file_name(lang)
  template_index_file_location = concat_paths(template_directory, index_file_name)

  try:
    template_index_file = read_file(template_index_file_location)
  except:
    return print_red(f'Cannot read {index_file_name} in {template_directory}')

  component_directory = get_component_dir(name, path)
  final_index_file_location = concat_paths(os.getcwd(), component_directory, index_file_name)
  final_index_file = update_content(template_index_file, [component_name_placeholder], [name])

  try:
    write_file(final_index_file_location, final_index_file)
  except:
    return print_red(f'Cannot write {index_file_name} in {component_directory}')

def create_component_file(name, path, lang, styles, styles_variant):
  template_component_file_name = get_template_component_file_name(lang)
  template_component_file_location = concat_paths(template_directory, template_component_file_name)

  try:
    component_file_template = read_file(template_component_file_location)
  except:
    return print_red(f'Cannot read {template_component_file_name} in {template_directory}')

  component_directory = get_component_dir(name, path)
  component_file_name = get_component_file_name(name, lang)

  final_component_file_location = concat_paths(os.getcwd(), component_directory, component_file_name)
  final_component_file = update_content(
    component_file_template,
    [ component_name_placeholder, component_css_class_placeholder, component_imports_placeholder ],
    [ name, get_component_template_classname_value(name, styles_variant), get_component_imports(name,  styles, styles_variant) ]  
  )

  try:
    write_file(final_component_file_location, final_component_file)
  except:
    return print_red(f'Cannot write {component_file_name} in {component_directory}')

def create_styles_file(name, path, styles, styles_variant):
  template_styles_file_name = get_component_styles_file_name('Component', styles, styles_variant)
  template_styles_file_location = concat_paths(template_directory, template_styles_file_name)

  try:
    template_styles_file = read_file(template_styles_file_location)
  except:
    return print_red(f'Cannot read {template_styles_file_name} in {template_directory}')

  component_directory = get_component_dir(name, path)
  component_styles_file_name = get_component_styles_file_name(name, styles, styles_variant)

  final_styles_file_location = concat_paths(os.getcwd(), component_directory, component_styles_file_name)
  final_styles_file = update_content(template_styles_file, [ component_css_class_placeholder ], [ get_component_css_class(name, styles_variant) ])

  try:
    write_file(final_styles_file_location, final_styles_file)
  except:
    return print_red(f'Cannot write {component_styles_file_name} in {component_directory}')

def rename_component_dir(name, path, new_name):
  rename_items([
    (
      concat_paths(os.getcwd(), get_component_dir(name, path)),
      concat_paths(os.getcwd(), get_component_dir(new_name, path))
    )
  ])

def update_index_file(name, path, new_name):
  update_file_content(
    [ 
      concat_paths(os.getcwd(), get_component_dir(name, path), 'index.js'),
      concat_paths(os.getcwd(), get_component_dir(name, path), 'index.ts'),
    ], 
    [ name ],
    [ new_name ]
  )

def update_component_file(name, path, new_name):
  update_file_content(
    [
      concat_paths(os.getcwd(), get_component_dir(name, path), f'{name}.jsx'),
      concat_paths(os.getcwd(), get_component_dir(name, path), f'{name}.tsx'), 
    ], 
    [ 
      name, 
      get_component_css_class(name, 'plain'), 
      get_component_css_class(name, 'modules') 
    ],
    [ 
      new_name, 
      get_component_css_class(new_name, 'plain'), 
      get_component_css_class(new_name, 'modules') 
    ]
  )

  rename_items([
    (
      concat_paths(os.getcwd(), get_component_dir(name, path), f'{name}.jsx'), 
      concat_paths(os.getcwd(), get_component_dir(name, path), f'{new_name}.jsx'),
    ),
    (
      concat_paths(os.getcwd(), get_component_dir(name, path), f'{name}.tsx'), 
      concat_paths(os.getcwd(), get_component_dir(name, path), f'{new_name}.tsx')
    )
  ])

def update_styles_file(name, path, new_name):
  update_file_content(
    [
      concat_paths(os.getcwd(), get_component_dir(name, path), f'{name}.css'),
      concat_paths(os.getcwd(), get_component_dir(name, path), f'{name}.module.css'), 
      concat_paths(os.getcwd(), get_component_dir(name, path), f'{name}.scss'), 
      concat_paths(os.getcwd(), get_component_dir(name, path), f'{name}.module.scss'), 
    ], 
    [ name, get_component_css_class(name, 'plain'), get_component_css_class(name, 'modules') ],
    [ new_name, get_component_css_class(new_name, 'plain'), get_component_css_class(new_name, 'modules') ]
  )

  rename_items([
    (
      concat_paths(os.getcwd(), get_component_dir(name, path), f'{name}.jsx'), 
      concat_paths(os.getcwd(), get_component_dir(name, path), f'{new_name}.jsx')
    ),
    (
      concat_paths(os.getcwd(), get_component_dir(name, path), f'{name}.tsx'), 
      concat_paths(os.getcwd(), get_component_dir(name, path), f'{new_name}.tsx')
    )
  ])

def update_file_content(paths: list[str], old: list[str], new: list[str]):
  for path in paths:
    if not os.path.exists(path): 
      return 
    
    file_content = read_file(path)
    new_file_content = update_content(file_content, old, new)
    write_file(path, new_file_content)

def rename_items(rename_pairs: list[(str, str)]):
  for pair in rename_pairs:
    if not os.path.exists(pair[0]):
      return
    
    os.rename(pair[0], pair[1])

# utils
def get_component_dir(name, path):
  return concat_paths(path, name)

def get_index_file_name(lang):
  index_file_dict = {
    "js": "index.js",
    "ts": "index.ts"
  }

  return index_file_dict[lang]

def get_template_component_file_name(lang):
  template_component_file_dict = {
    "js": "Component.jsx",
    "ts": "Component.tsx",
  }

  return template_component_file_dict[lang]

def get_component_file_name(name, lang):
  component_file_dict = {
    "js": f"{name}.jsx",
    "ts": f"{name}.tsx",
  }

  return component_file_dict[lang]

def get_component_imports(name, styles, styles_variant):
  styles_file = get_component_styles_file_name(name, styles, styles_variant)

  lines = []

  if (styles_variant == 'modules'):
    lines.append(f"import styles from \'./{styles_file}\'")
  if (styles_variant == 'plain'):
    lines.append(f"import './{styles_file}'")

  return "".join(lines)

def get_component_css_class(name, styles_variant):
  if (styles_variant == 'modules'): 
    return name

  css_class = ''

  for index in range(len(name)):
    if index == 0:
      css_class += name[index].lower()
      continue

    if name[index].isupper():
      css_class += f'-{name[index].lower()}'
    else:
      css_class += name[index]
    
  return css_class

def get_component_template_classname_value(name, styles_variant):
  css_class = get_component_css_class(name, styles_variant)

  if (styles_variant == 'modules'):
    return '{styles.' + f'{css_class}' + '}'
  if (styles_variant == 'plain'):
    return f'"{css_class}"'
  
  return ''

def get_component_styles_file_name(name, styles, styles_variant):
  styles = str(args.styles)
  styles_variant = str(args.styles_variant)

  file_name = name
  
  if (styles_variant == 'modules'): 
    file_name += '.module'

  file_name += f'.{styles}'

  return file_name  

# file system
def read_file(path: str) -> str:
  with open(path, "r", encoding="utf-8") as file:
    return file.read()
  
def write_file(path: str, content: str) -> None:
  with open(path, "w", encoding="utf-8") as file:
    file.write(content)

def create_folder(path: str):
  os.makedirs(path, exist_ok=True)

def is_folder_empty(folder_name: str) -> bool:
  path = os.path.join(os.getcwd(), folder_name)
  return os.path.isdir(path) and not bool(os.listdir(path))

def concat_paths(*path):
  return os.path.join(*path).replace('\\', '/')

def update_content(content: str, placeholders: list[str], replacers: list[str]) -> None:
  result = content

  for index in range(len(placeholders)):
    result = result.replace(placeholders[index], replacers[index])
  
  return result

# output
def print_red(text):
  print(f"\033[31m{text}\033[0m")

def print_yellow(text):
  print(f"\033[33m{text}\033[0m")

def print_green(text):
  print(f"\033[32m{text}\033[0m")

# execute cli
main()
