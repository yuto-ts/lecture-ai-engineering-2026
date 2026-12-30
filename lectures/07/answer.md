# 第7回 解答

## 演習

<!-- アカウント ID・メールアドレス・トークン・パスワード・画面の URL は書かないでください。`aws sts get-caller-identity` の `Arn` にはメールアドレスが含まれるので貼りません。plan は、problem.md の STEP 3 の手順 5 のコマンド（`terraform show -no-color day7.tfplan | sed ...`）の結果から貼ります。終わらなかった STEP は、空欄のままでかまいません。 -->

- STEP 3 の plan の最後の行：`Plan: 36 to add, 0 to change, 0 to destroy.`
- STEP 3 の plan のうち、`aws_lambda_function.chat` のブロック（`# aws_lambda_function.chat will be created` の行から、対応する `}` まで）：

```text
  # aws_lambda_function.chat will be created
  + resource "aws_lambda_function" "chat" {
      + architectures                  = (known after apply)
      + arn                            = (known after apply)
      + code_sha256                    = (known after apply)
      + filename                       = "./.build/chat_lambda.zip"
      + function_name                  = "simplechat-chat"
      + handler                        = "index.lambda_handler"
      + id                             = (known after apply)
      + invoke_arn                     = (known after apply)
      + last_modified                  = (known after apply)
      + memory_size                    = 128
      + package_type                   = "Zip"
      + publish                        = false
      + qualified_arn                  = (known after apply)
      + qualified_invoke_arn           = (known after apply)
      + region                         = "us-east-1"
      + reserved_concurrent_executions = -1
      + response_streaming_invoke_arn  = (known after apply)
      + role                           = (known after apply)
      + runtime                        = "python3.14"
      + signing_job_arn                = (known after apply)
      + signing_profile_version_arn    = (known after apply)
      + skip_destroy                   = false
      + source_code_hash               = "brxEawySDbKyPxuBaYHMWxOTTst568fAsfmeVyulcu0="
      + source_code_size               = (known after apply)
      + tags_all                       = {
          + "Environment" = "Dev"
          + "ManagedBy"   = "Terraform"
          + "Project"     = "simplechat"
        }
      + timeout                        = 30
      + version                        = (known after apply)

      + environment {
          + variables = {
              + "MODEL_ID"                = "us.amazon.nova-lite-v1:0"
              + "SHARED_BEDROCK_ROLE_ARN" = "arn:aws:iam::<ACCOUNT_ID>:role/simplechat-shared-bedrock"
            }
        }

      + ephemeral_storage (known after apply)

      + logging_config (known after apply)

      + tracing_config (known after apply)
    }
```

- STEP 4 の apply の最後の行：`Apply complete! Resources: 36 added, 0 changed, 0 destroyed.`
- STEP 4 の `cloudfront_distribution_id`：`E24FKHP9U363IC`
- STEP 5 のログイン前の API の結果（`curl` の 1 行目）：`HTTP/2 401`
- STEP 5 の Lambda のログ（STEP 5 の手順 7 のコマンドで表示された行）：

```text
2026-12-30T05:38:23 Using model: us.amazon.nova-lite-v1:0
2026-12-30T05:38:24 Bedrock response: {"output": {"message": {"content": [{"text": "サーバーレスは、クラウドコンピューティングのモデルであり、開発者がアプリケーションのコードを実行する環境を管理せず、バックエンドインフラストラクチャをプロバイダーが管理します。開発者は、特定のイベントに応じて実行される関数や処理を記述し、プロバイダーのサービスがそれらを動的にスケーリングして実行します。これにより、開発者はサーバー管理に関連する複雑さやコストから解放され、アプリケーションの開発とデプロイメントに集中できます。"}], "role": "assistant"}}, "stopReason": "end_turn", "usage": {"inputTokens": 14, "outputTokens": 121, "totalTokens": 135, "cacheReadInputTokenCount": 0, "cacheWriteInputTokenCount": 0}}
2026-12-30T05:38:24 REPORT RequestId: c77c8c8d-f65a-481a-b2fd-65e787fa543f	Duration: 3008.62 ms	Billed Duration: 3343 ms	Memory Size: 128 MB	Max Memory Used: 91 MB	Init Duration: 333.63 ms
2026-12-30T05:38:30 Using model: us.amazon.nova-lite-v1:0
2026-12-30T05:38:31 Bedrock response: {"output": {"message": {"content": [{"text": "1,280円の商品を3個購入した場合の合計金額を計算し、その合計金額から15%引きにした金額を求めます。\n\nまずは、商品の合計金額を計算します。\n\n\\[ 1,280 \\text{円} \\times 3 \\text{個} = 3,840 \\text{円} \\]\n\n次に、この合計金額から15%引きを計算します。\n\n15%を100で割って小数に直します。\n\n\\[ 15\\% = \\frac{15}{100} = 0.15 \\]\n\n次に、合計金額にこの割合を掛けて割引額を計算します。\n\n\\[ 3,840 \\text{円} \\times 0.15 = 576 \\text{円} \\]\n\n次に、合計金額から割引額を引いて、割引後の金額を計算します。\n\n\\[ 3,840 \\text{円} - 576 \\text{円} = 3,264 \\text{円} \\]\n\nしたがって、1,280円の商品を3個購入し、合計から15%引きにすると、3,264円になります。"}], "role": "assistant"}}, "stopReason": "end_turn", "usage": {"inputTokens": 37, "outputTokens": 302, "totalTokens": 339, "cacheReadInputTokenCount": 0, "cacheWriteInputTokenCount": 0}}
2026-12-30T05:38:31 REPORT RequestId: 92ff2686-1e2a-4a7a-a079-f29288b047ff	Duration: 1178.67 ms	Billed Duration: 1179 ms	Memory Size: 128 MB	Max Memory Used: 91 MB
2026-12-30T05:38:39 Using model: us.amazon.nova-lite-v1:0
2026-12-30T05:38:39 Bedrock response: {"output": {"message": {"content": [{"text": "The meeting has been postponed to next Tuesday. Please share the materials by the day before."}], "role": "assistant"}}, "stopReason": "end_turn", "usage": {"inputTokens": 30, "outputTokens": 19, "totalTokens": 49, "cacheReadInputTokenCount": 0, "cacheWriteInputTokenCount": 0}}
2026-12-30T05:38:39 REPORT RequestId: ef81b683-b762-4a40-b7fd-142d3797daca	Duration: 390.41 ms	Billed Duration: 391 ms	Memory Size: 128 MB	Max Memory Used: 91 MB
```

- 気づき・疑問：

## 宿題

<!-- 基礎・実装・発展1・発展2の順に進め、できたところまで書いて提出します。 -->

- どこまで進んだか：実装
- やったこと：simplechat を配布された AWS アカウントにデプロイし、公開範囲と推論の月額を調べました。その後、モデルを Nova Lite から Nova Micro に変え、同じ 3 つの質問で結果を比べてから元に戻しました。
- 基礎の記録（動作・公開範囲・構成・月額試算。実装・発展1・発展2 は下の欄に書きます）：

**動作**

2026-12-30 05:38（UTC）に、ログインした画面から質問を 3 つ送りました。質問ごとに会話をクリアしたので、入力に前の会話は含まれていません。3 問とも自分のアカウントの Bedrock が応答し、共有の Bedrock への切り替え（`Switching`）はログにありませんでした。

| 質問 | モデル | 入力トークン | 出力トークン | Lambda の実行時間 |
|---|---|---:|---:|---:|
| 1. サーバーレスとは何ですか？3文で説明してください。 | `us.amazon.nova-lite-v1:0` | 14 | 121 | 3,009 ms（ほかに初期化 334 ms） |
| 2. 1,280円の商品を3個買い、合計から15%引きにすると、いくらですか？計算過程も書いてください。 | 同上 | 37 | 302 | 1,179 ms |
| 3. 次の文を英語に訳してください。「会議は来週の火曜日に延期されました。資料は前日までに共有してください。」 | 同上 | 30 | 19 | 390 ms |

**公開範囲**

| 対象 | 使える人 | 確かめたこと |
|---|---|---|
| 画面の URL | URL を知っている人は誰でもログイン画面を開ける | ログインせずに開くと 200 |
| 画面ファイルの S3 バケット | CloudFront だけ | `index.html` を S3 から直接取ると 403 |
| 質問の API | Cognito でログインした人だけ | トークンなしの POST は 401 |
| サインアップ | 管理者だけがユーザーを作れる | ユーザープールの `AllowAdminCreateUserOnly` が `true`。登録したのは自分のアドレス 1 つ |

ログインしないと、質問を送れません。

**構成**

| 役割 | 対応する主なリソース |
|---|---|
| 画面の配信 | `aws_cloudfront_distribution.website`、`aws_cloudfront_origin_access_control.website` |
| 画面ファイルの保存 | `aws_s3_bucket.website`、`aws_s3_object.index_html`、`aws_s3_object.frontend`、`aws_s3_object.config_js` |
| 利用者の認証 | `aws_cognito_user_pool.chatbot`、`aws_cognito_user_pool_client.chatbot`、`aws_cognito_user.allowed` |
| API の入口 | `aws_api_gateway_rest_api.chatbot`、`aws_api_gateway_stage.prod`、`aws_api_gateway_authorizer.cognito`（トークンの確認） |
| アプリの処理 | `aws_lambda_function.chat`、`aws_iam_role.chat_lambda` |
| 回答の生成 | Bedrock 自体のリソースはなく、`aws_iam_role_policy.chat_lambda_bedrock` の権限と、Lambda の環境変数 `MODEL_ID` で呼び出す |
| ログ | `aws_cloudwatch_log_group.chat_lambda` |

**月額試算（推論だけ）**

- 質問数の仮定：利用者 100 人 × 1 日 10 回 × 20 日 = 20,000 回
- 1 回あたりのトークン数：上の 3 問の平均で、入力 27、出力 147.3
- Nova Lite の単価：100 万トークンあたり入力 0.06 ドル、出力 0.24 ドル（us-east-1、オンデマンド）。料金ページの表を読み取れなかったので、AWS が公開している[価格リスト](https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/AmazonBedrock/current/us-east-1/index.json)（2026-12-29 版）の値を使いました。
- 計算：20,000 ×（27 × 0.06 ＋ 147.3 × 0.24）÷ 1,000,000 = **約 0.74 ドル/月**

どの質問も会話の 1 回目として計算しています。会話を続けると、それまでの会話が入力に加わり、金額は増えます。Lambda、API Gateway、CloudFront、S3、CloudWatch Logs の料金は計算していません。

- AI ツールを使った箇所と、自分で確かめた範囲：
  - Claude Code が行ったこと：Terraform の実行、`curl` での確認、3 つの質問文の作成と画面からの送信、ログの集計、単価の調査と試算、実装の変更案、この `answer.md` の下書き。
  - 自分で行ったこと：AWS へのログインと CLI の承認、apply の承認、招待メールの受け取り、アプリへの初回ログイン。
- 気づき・疑問：

### 実装 の記録

<!-- 実装まで進んだら書きます。 -->

- 変更したところと理由：`terraform.tfvars` の `model_id` を `us.amazon.nova-lite-v1:0` から `us.amazon.nova-micro-v1:0` に変えました。Nova Micro の単価は入力・出力とも Nova Lite の約 58%（100 万トークンあたり 0.035 ドルと 0.14 ドル）なので、短い質問で回答に違いが出るかを確かめるためです。
- plan の差分（最後の行と、変わるリソース）：`Plan: 0 to add, 1 to change, 0 to destroy.` 変わるのは `aws_lambda_function.chat` の環境変数 `MODEL_ID` だけでした。

```text
  # aws_lambda_function.chat will be updated in-place
  ~ resource "aws_lambda_function" "chat" {
      ~ environment {
          ~ variables = {
              ~ "MODEL_ID"                = "us.amazon.nova-lite-v1:0" -> "us.amazon.nova-micro-v1:0"
                # (1 unchanged element hidden)
            }
        }
    }
```

（変わらない属性の行は省いています）

- 変更の前後の結果（同じ質問での違い）：各質問を 1 回ずつ送った結果です。

| 質問 | 出力トークン（Lite → Micro） | 実行時間（Lite → Micro） | 回答の違い |
|---|---:|---:|---|
| 1. 説明 | 121 → 83 | 3,009 → 2,816 ms | どちらも 3 文。Micro には「インフラストラク（サーバー）」という途中で切れた語があった |
| 2. 計算 | 302 → 244 | 1,179 → 1,034 ms | どちらも 3,264 円で正解 |
| 3. 英訳 | 19 → 19 | 390 → 362 ms | 同じ英文 |

入力トークンは 3 問とも同じでした。質問 1 は、どちらのモデルでも Lambda の起動直後の実行です。月額は、同じ仮定（20,000 回、出力は Micro の平均 115.3 トークン）で約 0.34 ドルになり、Lite の約 46% です。

`temperature` が 0.7 なので、同じモデルでも回答は毎回変わります。実際に、元に戻した後の Lite では、質問 1 の出力が 98 トークンでした。1 回ずつの比較なので、出力の長さや実行時間の差がモデルによるものかどうかは判断できません。

- 戻し方と、戻した結果：`terraform.tfvars` の `model_id` を `us.amazon.nova-lite-v1:0` に書き直し、plan（`Plan: 0 to add, 1 to change, 0 to destroy.`）と apply（`Resources: 0 added, 1 changed, 0 destroyed.`）をしました。もう一度 plan すると `No changes.` になり、質問 1 を送ると、ログに `Using model: us.amazon.nova-lite-v1:0` と出ました。

### 発展1 の記録

<!-- 発展1 まで進んだら書きます。API キーは書きません。 -->

- 接続先と、使ったモデル：
- API の仕様（認証・リクエストとレスポンスの形）：
- API キーの渡し方：
- 観測した失敗と、その原因・修正の根拠：
- 動作の結果（Lambda のログなど）：
- 元に戻した結果（発展2 に進む場合。plan の最後の行と、ログの `Using model:`）：

### 発展2 の記録

<!-- 発展2 まで進んだら書きます。plan やログは、必要な部分を貼り付けてかまいません（アカウント ID・メールアドレスは伏せます。plan は STEP 3 の手順 5 のコマンドの結果から貼ります）。 -->

- 2-1 判断の基準（Green を出す前に決めたもの）：
- 2-1 Green の変更：
- 2-1 各段階の plan の最後の行（エイリアス化・カナリア・切り替え・切り戻し）：
- 2-1 カナリアの結果（バージョンごとの回数、ログで見た違い）：
- 2-1 切り替えたか、切り戻したか、その理由：
- 2-1 切り戻しにかかった時間：
- 2-1 Terraform を通さずに切り戻したときの plan と、どちらにそろえたか：
- 2-2 使った AI と、指示（貼り付け）：
- 2-2 ① デプロイの報告と、自分の判断：
- 2-2 ② カナリアの状況の報告と、自分の判断：
- 2-2 ③ 切り替えの報告と、自分の判断：
- 2-2 AI の誤り・ルールに反した動き、自分で行った 2-1 との違い：

## 片付け

<!-- 宿題まで書き終え、もう AWS を使わないと決めたときに片付けて、この欄を書いて push します。
     期限を過ぎても発展を続ける場合は「後で行う」を選んで予定の時期を書き、片付けたらこの欄を書き直して push します。 -->

- 片付けの状況：済（2026-12-30）
- `terraform destroy` の最後の行：`Apply complete! Resources: 0 added, 0 changed, 36 destroyed.`（`terraform plan -destroy -out=...` で対象を確かめ、その plan を apply したので、`Destroy complete!` ではなくこの表示になりました）
- state 用のバケットの削除（`delete-state-bucket.sh` の最後の行。バケット名に含まれるアカウント ID は伏せます）：macOS 標準の bash 3.2 では、スクリプトが `--query` の構文エラーで止まりました。同じ処理（すべての版の削除とバケットの削除）を AWS CLI で直接行い、S3 のバケットが 0 件になったことを確かめました。
