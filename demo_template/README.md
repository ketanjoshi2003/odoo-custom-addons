# Demo Template — reusable Odoo 19 module starter

A minimal **working** module you can copy and rename to start any new module.
It already contains the pieces most modules need:

| Piece | File | What it shows |
|---|---|---|
| Model | `models/demo_item.py` | Char, Text, Boolean, Selection fields |
| Views | `views/demo_item_views.xml` | list, form, **search** (incl. filter + Group By), action, menu |
| Root menu | `views/menus.xml` | top-level menu entry |
| Access rights | `security/ir.model.access.csv` | full CRUD for regular internal users |
| Manifest | `__manifest__.py` | data file list, dependencies, application flag |

## How to use it

1. Copy the folder into your addons path (it is already in `custom-addons`):

   ```bash
   cd ~/workspace/odoo19
   cp -r ../custom-addons/demo_template ../custom-addons/my_new_module
   ```

2. Search & replace these placeholder strings in the copied folder:

   | Find | Replace with | Where |
   |---|---|---|
   | `Demo Template` / `demo_template` | your module name | `__manifest__.py`, `views/menus.xml`, folder name |
   | `demo.item` | your model technical name (e.g. `school.student`) | model, all views, manifest view names |
   | `model_demo_item` | `model_` + your model with dots → underscores | `security/ir.model.access.csv` |
   | `DemoItem` | your Python class name | `models/demo_item.py` |
   | `demo_item` | your file/record id prefix | file names, `models/__init__.py`, XML record ids |

   You can rename the files too (`demo_item.py` → `student.py`, etc.) as long as you update the matching `from . import ...` lines and manifest data paths.

3. Replace the example fields in `models/demo_item.py` and the matching `<field>` lines in `views/demo_item_views.xml`. Add your extra security rows to the CSV (one per model per group).

4. Install or upgrade it:

   ```bash
   # new module (first install)
   ./odoo-bin --addons-path=addons,../custom-addons -d odoo19 -i my_new_module

   # after changing XML/CSV
   ./odoo-bin --addons-path=addons,../custom-addons -d odoo19 -u my_new_module
   ```

   If you created the module folder while Odoo was running, update the module list first (Apps → ⋮ → Update Modules List).

## Important Odoo 19 detail

In a search view, the Group By section is a **bare `<group>`**:

```xml
<group>
    <filter name="group_by_state" string="Status" context="{'group_by': 'state'}"/>
</group>
```

Do **not** add `expand="0"` or `string="Group By"` to `<group>` — Odoo 19's RNG validator rejects those attributes and the module upgrade fails. Odoo renders the "Group By" heading itself.
