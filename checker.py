import yaml
import re
import pandas as pd

# -------------------------------
# Load YAML with safe handling
# -------------------------------
class NoTagLoader(yaml.SafeLoader):
    pass

def unknown_constructor(loader, tag_suffix, node):
    return loader.construct_scalar(node)

NoTagLoader.add_multi_constructor('', unknown_constructor)


# -------------------------------
# Define best practices
# -------------------------------
naming_rules = {
    "Screens": r"^scr_.*",
    "Labels": r"^lbl_.*",
    "Text Inputs": r"^txt_.*",
    "Collections": r"^col_.*",
    "Global Variables": r"^gbl_.*",
    "Context Variables": r"^loc_.*",
    "Buttons": r"^btn_.*",
    "Galleries": r"^gal_.*",
    "Dropdowns": r"^ddl_.*"
}


# -------------------------------
# Recursive extractor
# -------------------------------
def extract_controls(node, invalid_controls, parent=""):
    if isinstance(node, dict):
        for key, value in node.items():
            # Check if this looks like a control
            if isinstance(value, dict) and "Control" in value:
                control_name = key.strip()
                control_type = value.get("Control", "")

                # Match against best practices
                matched = False
                for rule_name, pattern in naming_rules.items():
                    if re.match(pattern, control_name):
                        matched = True
                        break

                if not matched:
                    invalid_controls.append({
                        "Control Name": control_name,
                        "Control Type": control_type,
                        "Parent": parent
                    })

                # Recurse for children
                if "Children" in value:
                    extract_controls(value["Children"], invalid_controls, parent=control_name)

            else:
                extract_controls(value, invalid_controls, parent=parent)

    elif isinstance(node, list):
        for item in node:
            extract_controls(item, invalid_controls, parent=parent)


# -------------------------------
# Main
# -------------------------------
def validate_controls(yaml_file, excel_file):
    with open(yaml_file, "r", encoding="utf-8") as f:
        data = yaml.load(f, Loader=NoTagLoader)

    invalid_controls = []
    extract_controls(data, invalid_controls)

    if invalid_controls:
        df = pd.DataFrame(invalid_controls)
        df.to_excel(excel_file, index=False)
        print(f"Invalid controls exported to {excel_file}")
    else:
        print("✅ All controls follow best practices.")



if __name__ == "__main__":
    input_yaml = "Screen.yaml"
    output_excel = "InvalidControls.xlsx"
    validate_controls(input_yaml, output_excel)