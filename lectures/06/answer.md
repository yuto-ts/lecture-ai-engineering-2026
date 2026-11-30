# 第6回 解答

## 演習

<!-- [tool call] の行は、表示された行をそのまま貼り付けてください。終わらなかった STEP は、空欄のままでかまいません。 -->

- STEP 1 のツールの名前：
- STEP 2 の [tool call]：
- STEP 3 の [tool call]：
- STEP 4 の [tool call]：
- 気づき・疑問：

## 宿題

<!-- 基礎・実装・発展のどれか1つに取り組めば完了です。 -->

- 取り組んだレベル：実装
- やったこと：
  - 第3回の `make_quiz` は作っていなかったので、`app/mcp_server.py` に `@server.tool()` を付けた `make_quiz(lecture: int, num_questions: int = 3)` を新しく書いた。用語集（`data/glossary.json`）からその回の用語を取り出し、「「用語」とは何ですか？」という問題と、定義を解答にしたものを JSON で返す
  - 範囲外のときは `return` でメッセージを返す。クイズを作れる回は用語集に用語がある回（第1・2・3・4・6回）とし、それ以外の回では作れる回の一覧を添える。問題数が 1〜5 の外のときは、指定できる範囲を返す
  - `tests/test_mcp_server.py` に 7 件のテストを足した（MCP 経由で一覧に出ること、正常時の形式、範囲外 5 パターンの文言）。`uv run pytest -q` は 28 件すべて通った
  - 比べるために、存在しない回のときだけ一時的に `raise ValueError(...)` に変えて同じ質問をし、確認後に `return` へ戻した
- 結果：
  - `--list-tools` に `glossary_make_quiz` が出た。引数は `{"lecture": integer, "num_questions": integer (default 3)}`。エージェント側（`mcp_agent.py`、`mcp_servers.json`）は変えていない
  - 正常系「第2回のクイズを2問作って」：`[tool call]   glossary_make_quiz({'num_questions': 2, 'lecture': 2})` が呼ばれ、事前学習とファインチューニングの 2 問が返った
  - `return` 版「第5回のクイズを作って」：
    ```text
    [tool call]   glossary_make_quiz({'num_questions': 3, 'lecture': 5})
    [tool return] glossary_make_quiz -> 第5回のクイズは作れません。用語集に第5回の用語がありません。クイズを作れる回: 第1回, 第2回, 第3回, 第4回, 第6回。この中から回を選んで、もう一度呼んでください。…
    ```
    モデルはこの文をそのまま読み、「作成できるのは第1・2・3・4・6回」と一覧を示して回の指定を促した。「第99回のクイズを作って」でも同じ形の `[tool return]` になった
  - `raise` 版「第99回のクイズを作って」：
    ```text
    [tool call]   glossary_make_quiz({'lecture': 99})
    [tool error]  glossary_make_quiz -> Error executing tool make_quiz
    ```
    `ValueError` に書いたメッセージはサーバーのログ（標準エラー）に出るだけで、モデルには `Error executing tool make_quiz` しか届かなかった。モデルは作れる回を知らないので、「第1回〜第N回など」とぼかして答えた
  - `raise` 版「第5回のクイズを作って」：モデルが同じ引数で呼び直し、2 回目も失敗して `UnexpectedModelBehavior: Tool 'glossary_make_quiz' exceeded max retries count of 1` で異常終了した。回答は表示されなかった
  - 「第99回のクイズを作って」を `return` 版で 2 回実行したところ、1 回目はツールを呼ばず（モデル応答 1 回）、「この講座は全12回など」と根拠のない回数を書いて断った。2 回目はツールを呼んだ
  - 「第2回のクイズを10問作って」では、モデルが docstring の「1〜5」を読んで `num_questions: 5` で呼んだので、問題数の範囲外メッセージは使われなかった
- 気づき・疑問：
  - `return` で返した文は、関数の戻り値としてそのままモデルに渡る。`raise` すると、この MCP サーバー（`MCPServer`）では例外の中身が隠され、モデルには定型文しか渡らない。モデルが次の行動（別の回を選ぶ、ユーザーに聞き返す）を決めるのに必要な情報は、`return` の文に入れる必要がある
  - `raise` では Pydantic AI が `ModelRetry` として扱い、モデルに呼び直させる。理由が分からないまま同じ引数で呼び直すと、リトライ上限（1 回）を超えて実行全体が止まった。回が存在しないような、呼び直しても直らない失敗は `return` で知らせるほうが合っていると考えた
  - 引数の範囲は docstring に書いておくと、モデルが呼ぶ前に合わせてくれた（10問 → 5問）。範囲外メッセージは、docstring だけでは防げない場合（存在しない回）の受け皿になっている
  - 第99回のようにモデルが「明らかに無い」と判断した場合は、ツールが呼ばれず、推測の回数（全12回）を答えることがあった。指示文に「回の範囲はツールで確かめる」と書けば減るのか、まだ試していない
  - 疑問：MCP の仕様では、ツールの失敗を `isError: true` の結果として返す方法もある。`MCPServer` で例外の文をそのままクライアントに渡す設定があるのか、調べていない
