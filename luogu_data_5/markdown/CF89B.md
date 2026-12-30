# CF89B Widget Library

- 难度：提高+/省选−（difficulty=5）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：256000 KB
- 题目链接：https://www.luogu.com.cn/problem/CF89B

## 题目描述

Vasya 编写了一款自己的图形用户界面库，并将其命名为 VTK（VasyaToolKit）。这个库的有趣之处在于控件可以相互嵌套。

在这个库中，一个控件就是图形界面中的一个元素。每个控件都有宽度和高度，占据屏幕上的某个矩形区域。所有控件都是 Widget 类型。为了方便，我们不去区分控件和它的类型。

控件类型 HBox 和 VBox 是 Widget 类型的子类，因此它们同样是 Widget 类型。HBox 和 VBox 是特别的控件，因为它们可以存放其他控件。这两种控件都有一个叫做 pack() 的方法，可以将其他控件直接打包进自身中。它们可以容纳多个控件，甚至可以重复容纳同一个控件——这样它们会分别显示在不同的位置。pack() 方法只保存引用到被打包控件的链接，因此，当被打包的控件发生变化时，作为其宿主的控件中显示的内容也会改变。

如果存在控件链 $ a=c_{1},c_{2},...,c_{k}=b $，且 $ k \geq 2 $，并且对于任何 $ 1 \leq i < k $，$ c_{i} $ 直接打包到 $ c_{i+1} $ 中，那么我们认为控件 $ a $ 被打包在控件 $ b $ 中。Vasya 的库明确禁止控件 $ a $ 打包到自身。任何尝试将控件互相打包到自身的行为都会立即引发错误。

此外，HBox 和 VBox 还有两个参数：border 和 spacing，分别由 set\_border() 和 set\_spacing() 方法设定。默认情况下，这两个参数的值都是 $ 0 $。

上图展示了 HBox 和 VBox 中控件的打包方式。HBox 和 VBox 会根据内部打包控件的大小自动调整自身尺寸。HBox 将控件水平排列，而 VBox 则是垂直排列。spacing 参数决定了相邻控件之间的距离，而 border 参数则决定了围绕所有打包控件的边框宽度。打包的控件按照调用 pack() 方法的顺序排列。如果 HBox 或 VBox 中没有控件被打包，其自身大小将为 $ 0 \times 0 $，与 border 和 spacing 参数无关。

控件都是通过一种脚本语言 VasyaScript 来创建和控制。在输入数据中可以找到这种语言的详细描述。

为了最终验证代码，Vasya 请你编写一个程序，用来计算在 VasyaScript 源代码中所有控件的尺寸。

## 输入格式

第一行是一个整数 $ n $，表示指令的数量（$ 1 \leq n \leq 100 $）。接下来 $ n $ 行，每行包含一条 VasyaScript 的指令。以下是可能的指令类型：

- "Widget [name]([x],[y])" —— 创建一个名称为 [name] 的 Widget 类型控件，宽度为 [x]，高度为 [y]。
- "HBox [name]" —— 创建一个名称为 [name] 的 HBox。
- "VBox [name]" —— 创建一个名称为 [name] 的 VBox。
- "[name1].pack([name2])" —— 将控件 [name2] 打包到控件 [name1] 中。控件 [name1] 必须是 HBox 或 VBox 类型。
- "[name].set\_border([x])" —— 将控件 [name] 的 border 参数设为 [x]。控件 [name] 必须是 HBox 或 VBox 类型。
- "[name].set\_spacing([x])" —— 将控件 [name] 的 spacing 参数设为 [x]。控件 [name] 必须是 HBox 或 VBox 类型。

所有指令行开头和结尾都没有空格，且指令中的单词之间恰好以一个空格分隔。数字与其他部分之间没有空格。

大小写敏感，例如，“wiDget x”是不正确的指令形式。输入数据中的大小写是正确的。

所有控件的名称仅由小写字母组成，长度为 1 到 10 个字符之间，各不相同。脚本中的所有数字均为 $ 0 $ �� $ 100 $ 之间的整数。

保证脚本中所有操作均在控件创建之后进行，且没有控件打包到自身。保证至少有一个控件被创建。

## 输出格式

对于每一个控件，按名称字典序排列，输出其名称、宽度和高度，每个值之间用空格隔开。

提示：输出时请不要在 C++ 中用 %lld 读取或输出 64 位整数。建议使用 cout 流（也可以用 %I64d 特殊符）。

 **本翻译由 AI 自动生成**

## 样例

### 样例输入 #1

```text
12
Widget me(50,40)
VBox grandpa
HBox father
grandpa.pack(father)
father.pack(me)
grandpa.set_border(10)
grandpa.set_spacing(20)
Widget brother(30,60)
father.pack(brother)
Widget friend(20,60)
Widget uncle(100,20)
grandpa.pack(uncle)
```

### 样例输出 #1

```text
brother 30 60
father 80 60
friend 20 60
grandpa 120 120
me 50 40
uncle 100 20
```

### 样例输入 #2

```text
15
Widget pack(10,10)
HBox dummy
HBox x
VBox y
y.pack(dummy)
y.set_border(5)
y.set_spacing(55)
dummy.set_border(10)
dummy.set_spacing(20)
x.set_border(10)
x.set_spacing(10)
x.pack(pack)
x.pack(dummy)
x.pack(pack)
x.set_border(0)
```

### 样例输出 #2

```text
dummy 0 0
pack 10 10
x 40 10
y 10 10
```

## 题解（共 2 篇，已抓取 2 篇）

### 题解 1：题解：CF89B Widget Library

- 作者：jch123（UID 709433）
- 发布时间：2025-08-07 16:16
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/ukv6o2hj

## 思路：
处理完每个块的包含关系、类型、两个参数后，通过若干次搜索，处理每个块大小关系
## 代码：
```cpp
#include<bits/stdc++.h>
using namespace std;
const int N=105;
map<string,int> mp;
vector<int> edge[N];
string a[N];
long long book[N],st[N],l[N],r[N],v1[N],v2[N];
//1:VBox 2:HBox
//v1:border v2:spacing
int len;
void dfs(int u)
{
	if(l[u]!=-1) return;
	l[u]=0;
	int flag=0;
	for(int v:edge[u])
	{
		dfs(v);
		if(book[u]==1) l[u]=max(l[u],l[v]),r[u]+=r[v];
		else r[u]=max(r[u],r[v]),l[u]+=l[v];
	}
	int m=edge[u].size();
	if(m)
	{
		if(book[u]==1) r[u]+=(m-1)*v2[u];
		else l[u]+=(m-1)*v2[u];
		l[u]+=2*v1[u],r[u]+=2*v1[u];
	}
}
int main()
{
	memset(l,-1,sizeof(l));
	ios::sync_with_stdio(0);
	cin.tie(0),cout.tie(0);
	int T;
	cin>>T;
	while(T--)
	{
		string s;
		cin>>s;
		if(s=="Widget")
		{
			cin>>s;
			string b="";
			int n=s.size();
			for(int i=0;i<n;i++)
			{
				if(s[i]=='(')
				{
					mp[b]=++len,l[len]=0,a[len]=b;
					int p=i+1;
					while(s[p]!=',')
					{
						l[len]=l[len]*10+int(s[p]-'0');
						p++;
					}
					p++;
					while(s[p]!=')')
					{
						r[len]=r[len]*10+int(s[p]-'0');
						p++;
					}
					break;
				}
				b+=s[i];
			}
		}
		else if(s=="VBox")
		{
			cin>>s;
			mp[s]=++len,a[len]=s,book[len]=1;
		}
		else if(s=="HBox")
		{
			cin>>s;
			mp[s]=++len,a[len]=s,book[len]=2;
		}
		else
		{
			int n=s.size();
			string b="",c="";
			for(int i=0;i<n;i++)
			{
				if(s[i]=='.')
				{
					if(s[i+1]=='s')
					{
//						cout<<"IN:"<<mp[b]<<" ";
						int x=0;
						for(int j=i+1;j<n-1;j++)
							if(s[j]>='0'&&s[j]<='9')
								x=x*10+int(s[j]-'0');
//						cout<<x<<endl;
						if(s[i+5]=='b') v1[mp[b]]=x;
						else v2[mp[b]]=x;
					}
					else
					{
						for(int j=i+6;j<n-1;j++) c+=s[j];
						edge[mp[b]].push_back(mp[c]);
					}
					break;
				}
				b+=s[i];
			}
		}
	}
	sort(a+1,a+len+1);
//	for(int i=1;i<=len;i++)
//		cout<<v1[mp[a[i]]]<<" "<<v2[mp[a[i]]]<<endl;
	for(int i=1;i<=len;i++)
	{
		dfs(mp[a[i]]);
		cout<<a[i]<<" "<<l[mp[a[i]]]<<" "<<r[mp[a[i]]]<<'\n';
	}
	return 0;
}
```

---

### 题解 2：题解：CF89B Widget Library

- 作者：Ag2WO4（UID 532320）
- 发布时间：2024-09-12 00:19
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/gsr28i5i

#### 前排提示：这是一篇 Python 题解！
中等规模模拟一道，码量不大。[一遍过](https://codeforces.com/contest/89/submission/280758489)。
#### 先放代码：
```python
a={}
from functools import*
for i in range(int(input())):
    exec('a['+str(input().split()[::-1])[1:-1]
    .replace(', ',' ').replace('(',"']=[")
    .replace(")' 'Widget'",',0,[]]')
    .replace(" 'VBox'",']=[0,0,1,[]]')
    .replace(" 'HBox'",']=[0,0,2,[]]')
    .replace(".pack']=[","'][3].append('")
    .replace(".set_border']=[","'][0]=")
    .replace(".set_spacing']=[","'][1]=")
    .replace(")'","')").replace("0')",'0')
    .replace("1')",'1').replace("2')",'2')
    .replace("3')",'3').replace("4')",'4')
    .replace("5')",'5').replace("6')",'6')
    .replace("7')",'7').replace("8')",'8')
    .replace("9')",'9'))
@lru_cache(maxsize=None)
def f(i):
    return[a[i][:2],
    [max(f(i)[0]for i in a[i][3])+2*a[i][0],
    sum(f(i)[1]for i in a[i][3])+2*a[i][0]+(len(a[i][3])-1)*a[i][1]]
    if a[i][3]else[0,0],
    [sum(f(i)[0]for i in a[i][3])+2*a[i][0]+(len(a[i][3])-1)*a[i][1],
    max(f(i)[1]for i in a[i][3])+2*a[i][0]]
    if a[i][3]else[0,0]][a[i][2]]
for i in sorted([i]+f(i)for i in a):print(*i)
```
#### 讲解：
本题使用一波流带走的写法。首先构建模型，字典里每个框都有四个属性：边框、间隔（对于单个框为横纵坐标）、类型、包含的框。使用字符串编辑和 ```exec()``` 函数的方法即可，如第一个样例将被编辑为：
```python
a['me']=[50,40,0,[]]
a['grandpa']=[0,0,1,[]]
a['father']=[0,0,2,[]]
a['grandpa'][3].append('father')
a['father'][3].append('me')
a['grandpa'][0]=10
a['grandpa'][1]=20
a['brother']=[30,60,0,[]]
a['father'][3].append('brother')
a['friend']=[20,60,0,[]]
a['uncle']=[100,20,0,[]]
a['grandpa'][3].append('uncle')
```
统计框最终大小时，依题意递归遍历包含的框，平铺边为长度和加间隔的包含数量减一倍加两倍边框，对齐边为最长长度加两倍边框。排序输出即可。因为框的大小和遍历顺序无关，使用记忆化搜索优化。

---

