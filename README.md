# 🛠️ PowerApps Control Naming Validator  

## 📌 Project Description  
PowerApps Control Naming Validator is a Python utility that validates **control naming conventions** in PowerApps YAML files. It checks whether controls (screens, buttons, labels, inputs, etc.) follow best practices using predefined regex rules. Any controls that **do not comply with naming standards** are exported into an Excel report for easy review and correction.  

## 🚀 Features  
- Loads and safely parses YAML files.  
- Applies naming convention rules (e.g., `scr_` for Screens, `btn_` for Buttons).  
- Recursively scans all controls, including nested children.  
- Generates an Excel report (`InvalidControls.xlsx`) highlighting controls with incorrect naming.  
- Provides a quick validation output in the console.  

## 📂 Example Naming Rules  
| Control Type        | Prefix Example |
|---------------------|----------------|
| Screens             | `scr_`         |
| Labels              | `lbl_`         |
| Text Inputs         | `txt_`         |
| Collections         | `col_`         |
| Global Variables    | `gbl_`         |
| Context Variables   | `loc_`         |
| Buttons             | `btn_`         |
| Galleries           | `gal_`         |
| Dropdowns           | `ddl_`         |

## ⚡ How It Works  
1. Place your exported **YAML file** (e.g., `Screen.yaml`) in the project folder.  
2. Run the script:  
   ```bash
   python validator.py
