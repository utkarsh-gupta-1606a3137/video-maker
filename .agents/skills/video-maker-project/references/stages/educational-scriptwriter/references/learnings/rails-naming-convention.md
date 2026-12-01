# Example from the Rails lesson

The teaching goal here is to explain why a shared naming convention can remove
repeated configuration while leaving room for exceptions. This example covers one
mapping in that lesson.

1. A story keeper organizes two collections. Both can be found, but each has a
   handwritten slip naming its shelf. When a third collection arrives, another
   slip has to be written.
2. The keepers agree to look for the shelf with the collection's name. Replay the
   same third collection. The keeper finds its shelf by name, with no new slip.
   Keep a handwritten instruction for an old shelf whose label differs.
3. Carry that relationship into Rails. An explicit naming slip corresponds to a
   configured table name. Applying the shared naming rule corresponds to Rails
   inferring that the `Post` model uses the `posts` table. An exception slip
   corresponds to setting `self.table_name = "ARTICLE_DATA"` for an existing
   legacy table. The naming rule only locates the shelf, just as the mapping
   doesn't create a table.

Visual intent for the passage is to make the keeper write and consult the slip
in one version, then find the same shelf by following the common rule in the
replay. At the technical connection, align the shelf and code labels with the
actions already shown. Choose the staging and terms that fit the next lesson's
own mechanism.

For the general teaching rationale, see [Gray and Holyoak on mapping causal relationships](https://reasoninglab.psych.ucla.edu/wp-content/uploads/sites/273/2021/12/Gray_Holyoak.2021.pdf).
