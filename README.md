在 local 端，對應 commit 打上版號(ex: VERSION=0.0.0)<br>
(記得也要去 setup.py 更新 version)
```
git tag $VERSION
git push origin $VERSION
```

在 local 端，安裝套件
```
pip install git+ssh://git@github.com:szx21023/flask-base.git@$VERSION
```

### 加入 subtree
```
git subtree add --prefix=flask_base git@github.com:szx21023/flask-base.git $VERSION --squash
```

### 拉取更新
```
git subtree pull --prefix=flask_base git@github.com:szx21023/flask-base.git $VERSION --squash
```

### 推回共用 repo
```
git subtree push --prefix=flask_base git@github.com:szx21023/flask-base.git $VERSION
```