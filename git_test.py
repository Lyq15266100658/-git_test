# @Version :1.0
# @Author  :Xiaoliu
# @File    :git_test.py
# @Time    :2025/10/8 16:50
print('git 的 用法 1 -- 回溯文件')
print('''
就是 git init ,建立一个隐藏的子文件
git add git_test.py
git commit -m "这是第一个说明" //这算是已经提交到仓库里了

git add git_test.py(修改之后的)
git commit -m "这是第二个说明" 

此时只要 git log //查看各个版本的版本号
然后 。git checkout 版本号 即可回溯到指定的版本中

''')
print('git 的 用法 2 -- 上传到github')
print('''
git push 仓库地址url //第一次
 后续
git push 即可
''')
