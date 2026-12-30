# AT_arc142_c [ARC142C] Tree Queries

- 难度：提高+/省选−（difficulty=4）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc142_c

## 题目描述

有一棵包含 $N$ 个顶点的树，每个顶点编号为 $1,\ldots,N$。  
对于每一对整数 $u,v\,\ (1\leq u,v\leq N)$，定义顶点 $u$ 和顶点 $v$ 之间的距离 $d_{u,v}$ 为：

- 在连接顶点 $u$ 和顶点 $v$ 的最短路径上包含的边的数量。

你可以进行 $0$ 次以上、$2N$ 次以下的如下询问：

- 指定满足 $1\leq u,v\leq N$ 且 $u+v>3$ 的整数 $u,v$，询问顶点 $u$ 和顶点 $v$ 的距离 $d_{u,v}$。

请你求出顶点 $1$ 和顶点 $2$ 之间的距离 $d_{1,2}$。

## 输入格式

**本题为交互题**（你的程序需要与评测程序通过输入输出进行交互）。

首先，你的程序会从标准输入读入一个正整数 $N$。

> $N$

之后，你可以进行询问。  
每次询问请按如下格式输出到标准输出（末尾需换行）：

> ? $u$ $v$

如果询问合法，你会从标准输入读入该询问的答案 $d_{u,v}$。

> $d_{u,v}$

如果你的询问格式错误、询问次数超限等导致询问被判为不合法，你会收到 $-1$ 作为回应。

```
-1
```

此时，评测程序会立即终止，判定你的提交为不正确。你的程序也应立即终止。

当你确定 $d_{1,2}$ 的值后，请按如下格式输出答案（末尾需换行）：

> ! $d_{1,2}$

## 输出格式

见上文交互格式说明。

## 提示

## 限制

- $3\leq N\leq 100$
- $N$ 是整数
- 树在交互开始前已确定

## 注意事项

- **每次输出后请务必刷新标准输出，否则可能会因超时（TLE）被判为不正确。**
- 输出答案后（或收到 $-1$ 后）请立即正常退出程序，否则评测结果不确定。
- 输出格式不正确时，评测结果不确定。
- 特别注意，不要输出多余的换行，否则会被判为格式错误。

## 输入输出样例

以下为当树结构如图所示时的交互样例：

![](https://cdn.luogu.com.cn/upload/vjudge_pic/AT_arc142_c/2372d0c2156cba417b179dc14ab627f8984c08d8.png)

输入 输出 说明  
`3` 首先给出整数 $N$。  
`? 1 3` 第一次询问，询问顶点 $1,3$ 的距离。  
`1` 返回顶点 $1,3$ 的距离。  
`? 2 2` 第二次询问，询问顶点 $2,2$ 的距离。  
`0` 返回顶点 $2,2$ 的距离。  
`? 2 3` 第三次询问，询问顶点 $2,3$ 的距离。  
`1` 返回顶点 $2,3$ 的距离。  
`? 3 1` 第四次询问，询问顶点 $3,1$ 的距离。  
`1` 返回顶点 $3,1$ 的距离。  
`? 3 2` 第五次询问，询问顶点 $3,2$ 的距离。  
`1` 返回顶点 $3,2$ 的距离。  
`? 2 2` 第六次询问，询问顶点 $2,2$ 的距离。  
`0` 返回顶点 $2,2$ 的距离。  
`! 2` 输出顶点 $1,2$ 的距离并结束。实际树中顶点 $1,2$ 的距离为 $2$，因此本次提交可以通过。

由 ChatGPT 4.1 翻译

## 题解（共 2 篇，已抓取 2 篇）

### 题解 1：题解：AT_arc142_c [ARC142C] Tree Queries

- 作者：Tenshi（UID 138960）
- 发布时间：2024-12-18 10:28
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/kx4rs0dh

## 分析

看到 $2n$ 次查询容易想到分别查询 $1, 2$ 号点到其他点的距离，我们记 $a[u], b[u]$ 分别代表点 $u$ 到 $1, 2$ 的距离。

然后开始分类讨论：

- 当 $1, 2$ 点相邻的时候：\
  可以知道对任意点 $u \geq 3$, $|a[u]-b[u]|$ 必然为 $1$。
- 而当 $1, 2$ 点不相邻的时候：\
  一定存在至少一个点 $u_0$ 在 $1, 2$ 号点中间，那答案 $res$ 就是 $a[u_0]+b[u_0]$。而这个 $res$ 可以通过求 $\min_u a[u]+b[u]$ 简单地得到。

这题核心就是这样上述两种情况，但其实有一个巨坑的细节：

当点数 $n$ 为 $4$ 时，即使对任意点 $u \geq 3$，$|a[u]-b[u]|$ 为 $1$，也并不一定意味着答案为 $1$，请注意特判处理这种情况。

## AC 代码：

```cpp
// Problem: C - Tree Queries
// Contest: AtCoder - AtCoder Regular Contest 142
// URL: https://atcoder.jp/contests/arc142/tasks/arc142_c
// Memory Limit: 1024 MB
// Time Limit: 2000 ms
// 
// Powered by CP Editor (https://cpeditor.org)

#include<bits/stdc++.h>
using namespace std;
 
#define debug(x) cerr << #x << ": " << (x) << endl
#define rep(i,a,b) for(int i=(a);i<=(b);i++)
#define dwn(i,a,b) for(int i=(a);i>=(b);i--)
#define pb push_back
#define all(x) (x).begin(), (x).end()
 
#define x first
#define y second
using pii = pair<int, int>;
using ll = long long;
 
inline void read(int &x){
    int s=0; x=1;
    char ch=getchar();
    while(ch<'0' || ch>'9') {if(ch=='-')x=-1;ch=getchar();}
    while(ch>='0' && ch<='9') s=(s<<3)+(s<<1)+ch-'0',ch=getchar();
    x*=s;
}

const int N=110;

int a[N], b[N];

int q(int fir, int sec){
	cout<<"? "<<fir<<" "<<sec<<endl;
	int x; cin>>x;
	return x;
}

void o(int x){
	cout<<"! "<<x<<endl;
}

void solve(){
	int n; cin>>n;
	rep(i, 3, n) a[i]=q(1, i);
	rep(i, 3, n) b[i]=q(2, i);
	bool fl=true;
	rep(i, 3, n) if(abs(a[i]-b[i])!=1) fl=false;
	if(fl){
		int res=1;
		if(n==4){
			if(q(3, 4)==1 && a[3]+b[3]==3 && a[4]+b[4]==3) res=3;
		}
		o(res);
	}
	else{
		int res=1e9;
		rep(i, 3, n) res=min(res, a[i]+b[i]);
		o(res);
	}
}

signed main(){
	solve();	
	return 0;
}
```

---

### 题解 2：AT_arc142_c

- 作者：gcx114514（UID 575275）
- 发布时间：2024-02-05 21:58
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/pv5f5vyp

首先我们可以使用 $n-2$  次询问查询出所有点到 1 的距离（除了 2 号），取出其中距离 1 号点为 1 的节点则这些节点一定是 1 的儿子（同时也区分出不同子树）。现在对于两种不同情况，分别为:只有一个距离点 1 的点和有多个。

先考虑有多个点:我们可以发现求点 2 到这些点的距离，如果每个都相同那么表示点 2 也是距离 1 号点 1 的点，即点 1 和 2 距离为 1。如果不是全部相同，那么说明点 2 是 1 号点某个儿子子树中的点，而这个儿子就是距离二号点最近的那个，那么点 1 和点 2 距离为该儿子到 2 号点的距离加一。

其次如果只有一个点距离 1 号距离为 1（设为点 $p$）并且点 2 到这个点的距离为 2，那么就要分类讨论（因为 1，2 的距离既可以是 1，也可以是 3）。

那么我们可以先假设距离为 3，那么一定存在且仅存在一个点到 2 距离为 1，到 1 距离为 2（设为点 $q$）。那么点 $p$ 与点 $q$ 的距离一定为 1，否则点 1，2 距离为 1。

既然这样，那么我们可以在使用 $n-3$ 次求出点 2 到其他所有点的距离找出是否存在点 $q$ 即可解决。所以最坏情况下会使用 $n-4$ 次操作完成。


```cpp
#include <bits/stdc++.h>
#define int long long 
using namespace std;
const int Max=110;
int dis[Max][Max];
queue<int>q;
signed main(){
	int n;
	cin>> n;
	int ma=-1,mi=10000;
	for(int i=3;i<=n;++i){
		cout << "? 1 "<< i << endl;
		int x;
		cin>> x;
		dis[i][1]=dis[1][i]=x;
		if(x==1)q.push(i);
	}
	if(q.empty()){
		cout << "! 1"<< endl;
		return 0;
	}
	int j=q.size();
	if(j==1){
		int k=q.front();
		int pos=0;
		for(int i=3;i<=n;++i){
			if(i!=k){
				cout << "? 2 "<< i << endl;
				int x;
				cin>> x;
				if(x==1&&dis[1][i]==2){
					pos=i;
					break;
				}
			}
		}
		if(pos){
			cout << "? "<< pos << ' '<< k << endl;
			int x;
			cin>> x;
			if(x==1) {
				cout << "! 3"<<endl;
				return 0;
			}else{
				cout << "! 1"<<endl;
				return 0;
			}
		}else{
			cout << "? 2 "<< k << endl;
			int x;
			cin>> x;
			cout << "! " << x+1 << endl;
			return 0;
		}
	}
	while(!q.empty()){
		int z=q.front();
		q.pop();
		cout << "? 2 "<< z << endl;
		int x;
		cin>> x;
		ma=max(ma,x);
		mi=min(mi,x);
	}
	if(ma==2){
		cout << "! 1" << endl;
	}else{
		cout << "! "<< 1+mi << endl;
	}
	return 0;
}

```

---

