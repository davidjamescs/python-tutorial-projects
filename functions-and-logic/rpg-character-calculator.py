def create_character(name, strength, intelligence, charisma):
  # Validate name is a string
  if not isinstance(name, str):
    return "The character name should be a string."

  # Validate name is not empty
  if name == "":
    return "The character should have a name."

  # Validate name length
  if len(name) > 10:
    return "The character name is too long."

  # Validate name contains no spaces
  if " " in name:
    return "The character name should not contain spaces."

  # Validate stats are integers
  for stat in (strength, intelligence, charisma):
    if not isinstance(stat, int) or isinstance(stat, bool):
      return "All stats should be integers."

  # Validate stats are no less than 1
  for stat in (strength, intelligence, charisma):
    if stat < 1:
      return "All stats should be no less than 1."

  # Validate stats are no more than 4
  for stat in (strength, intelligence, charisma):
    if stat > 4:
      return "All stats should be no more than 4."

  # Validate sum of stats equals 7
  if strength + intelligence + charisma != 7:
    return "The character should start with 7 points."

  # Format the output with full and empty dots
  str_dots = "●" * strength + "○" * (10 - strength)
  int_dots = "●" * intelligence + "○" * (10 - intelligence)
  cha_dots = "●" * charisma + "○" * (10 - charisma)

  return f"{name}\nSTR {str_dots}\nINT {int_dots}\nCHA {cha_dots}"
