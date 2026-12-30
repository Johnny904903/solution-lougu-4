# AT_arc107_c [ARC107C] Shuffle Permutation

- 难度：提高+/省选−（difficulty=4）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc107_c

## 题目描述

给定一个 $N \times N$ 的矩阵和一个整数 $K$。该矩阵的第 $i$ 行第 $j$ 列的元素为 $a_{i,j}$。这个矩阵包含了 $1, 2, \dots, N^2$ 的所有数，每个数恰好出现一次。

sigma 君可以按任意顺序、任意次数进行以下两种操作：

- 对于一对 $x, y$（$1 \leq x < y \leq N$），如果对所有 $i$（$1 \leq i \leq N$），都有 $a_{i,x} + a_{i,y} \leq K$，则可以交换矩阵的第 $x$ 列和第 $y$ 列。
- 对于一对 $x, y$（$1 \leq x < y \leq N$），如果对所有 $i$（$1 \leq i \leq N$），都有 $a_{x,i} + a_{y,i} \leq K$，则可以交换矩阵的第 $x$ 行和第 $y$ 行。

问最终能够得到多少种不同的矩阵？请输出答案对 $998244353$ 取模后的结果。

## 输入格式

输入以如下格式从标准输入读入：

> $N$ $K$ $a_{1,1}$ $a_{1,2}$ $\dots$ $a_{1,N}$ $a_{2,1}$ $a_{2,2}$ $\dots$ $a_{2,N}$ $\dots$ $a_{N,1}$ $a_{N,2}$ $\dots$ $a_{N,N}$

## 输出格式

输出最终能够得到的不同矩阵的种数，对 $998244353$ 取模。

## 样例

### 样例输入 #1

```text
3 13
3 2 7
4 8 9
1 6 5
```

### 样例输出 #1

```text
12
```

### 样例输入 #2

```text
10 165
82 94 21 65 28 22 61 80 81 79
93 35 59 85 96 1 78 72 43 5
12 15 97 49 69 53 18 73 6 58
60 14 23 19 44 99 64 17 29 67
24 39 56 92 88 7 48 75 36 91
74 16 26 10 40 63 45 76 86 3
9 66 42 84 38 51 25 2 33 41
87 54 57 62 47 31 68 11 83 8
46 27 55 70 52 98 20 77 89 34
32 71 30 50 90 4 37 95 13 100
```

### 样例输出 #2

```text
348179577
```

## 提示

### 限制条件

- $1 \leq N \leq 50$
- $1 \leq K \leq 2N^2$
- $a_{i,j}$ 是 $1, 2, \dots, N^2$ 的一个排列
- 输入的所有数均为整数

### 样例解释 1

例如，可以选择 $x=1, y=2$ 交换列向量，得到如下矩阵：
```
2 3 7
8 4 9
6 1 5
```
之后再选择 $x=1, y=3$ 交换行向量，得到如下矩阵：
```
6 1 5
8 4 9
2 3 7
```

由 ChatGPT 4.1 翻译

## 题解（共 12 篇，已抓取 12 篇）

### 题解 1：题解：AT_arc107_c [ARC107C] Shuffle Permutation

- 作者：CocoonBroken（UID 1040109）
- 发布时间：2026-10-26 14:55
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/j2faiva9

题意已经够简洁了不再赘述。

首先有一个显然的结论：交换行与交换列的操作是独立的，即更改交换行和交换列的顺序，最后的结果是不变的。因为交换一行或一列后，每一列或每一行的每一个对应的值都没变。

那么我们就可以将交换列或行的操作分开处理。

假设第 $i$ 行和第 $j$ 行可以交换，第 $i$ 行和第 $k$ 行可以交换，那么第 $j$ 行和第 $k$ 行可以通过 $i$ 进行交换。因此，如果将可以交换的行连边，一个连通块内的所有行可以任意交换。令其大小为 $x$，那么其贡献为 $x!$。列同理。

因此总答案就是，所有行连通块贡献之积乘以所有列连通块贡献之积。

判断行或列可以交换时，只要枚举两行或两列，判断每一组对应元素是否合法。时间复杂度 $\mathcal{O}(n^3)$。求每个连通块大小，可以通过 bfs 在 $\mathcal{O}(n)$ 的时间复杂度下求出。阶乘可以提前 $\mathcal{O}(n)$ 预处理得到。

总时间复杂度 $\mathcal{O}(n^3)$。

代码：
```cpp
#include<bits/stdc++.h>
using namespace std;
const int N=55;
typedef long long ll;
const ll mod=998244353;
int n,k,a[N][N];
ll fac[N];
vector<int>g[N];
bool vis[N];
inline void solve(){
	cin>>n>>k;
	for(int i=1;i<=n;++i)for(int j=1;j<=n;++j)cin>>a[i][j];
	for(int x=1;x<=n;++x){
		for(int y=x+1;y<=n;++y){
			bool flag=true;
			for(int i=1;i<=n;++i)if(a[x][i]+a[y][i]>k)flag=false;
			if(flag)g[x].emplace_back(y),g[y].emplace_back(x);
		}
	}
	ll res=1;
	for(int i=1,cnt;i<=n;++i){
		if(vis[i])continue;
		queue<int>q;q.push(i);
		vis[i]=true;cnt=1;
		while(!q.empty()){
			int x=q.front();q.pop();
			for(int y:g[x])if(!vis[y])vis[y]=true,q.push(y),++cnt;
		}
		res*=fac[cnt];
		res%=mod;
	}
	for(int i=1;i<=n;++i)g[i].clear(),vis[i]=false;
	for(int x=1;x<=n;++x){
		for(int y=x+1;y<=n;++y){
			bool flag=true;
			for(int i=1;i<=n;++i)if(a[i][x]+a[i][y]>k)flag=false;
			if(flag)g[x].emplace_back(y),g[y].emplace_back(x);
		}
	}
	for(int i=1,cnt;i<=n;++i){
		if(vis[i])continue;
		queue<int>q;q.push(i);
		vis[i]=true;cnt=1;
		while(!q.empty()){
			int x=q.front();q.pop();
			for(int y:g[x])if(!vis[y])vis[y]=true,q.push(y),++cnt;
		}
		res*=fac[cnt];
		res%=mod;
	}
	cout<<res<<'\n';
	return;
}
int main(){
	ios::sync_with_stdio(false);
	cin.tie(0);cout.tie(0);
	fac[0]=1;
	for(int i=1;i<N;++i)fac[i]=fac[i-1]*i%mod;
	int _=1;
	while(_--)solve();
	return 0;
}
/*
华风夏韵，洛水天依！
*/
```
[记录](https://atcoder.jp/contests/arc107/submissions/80403402)。

---

### 题解 2：题解：AT_arc107_c [ARC107C] Shuffle Permutation

- 作者：fragile_cym（UID 532458）
- 发布时间：2026-10-26 14:34
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/z09i8ogo

[AC 记录](https://atcoder.jp/contests/arc107/submissions/80398753)

不难发现把两行交换后不影响任意两列的交换可行性，把两列交换后不影响任意两行的交换可行性，所以可以将行与列的操作分开。

我们将问题改为交换两行的编号，求可以交换出的编号排列数。我们发现一件事情，如果第 $i$ 行和第 $j$ 行的编号可以交换，第 $i$ 行和第 $k$ 行的编号可以交换，那么可以先交换 $(i,j)$，再交换 $(i,k)$，再交换 $(i,j)$ 来交换 $(j,k)$。所以只要某几行在交换关系构成的图中是连通的，那么就可以将这几行换成任意顺序。我们求出所有能交换的行 $(i,j)$，用并查集找出每个连通块的大小，将答案乘上其阶乘即可。时间复杂度 $O(n^3)$。

# AC 代码
```cpp
#include<bits/stdc++.h>
using namespace std;
typedef long long ll;
const int N = 60,mod = 998244353;
int a[N][N],n,k;

int id[N*2],sz[N*2];
void reset(int n){
	for(int i = 1;i <= n;i++) id[i] = i,sz[i] = 1;
}
int root(int x){
	return (x==id[x]?x:id[x] = root(id[x]));
}
void unite(int x,int y){
	int U = root(x),V = root(y);
	if(U!=V){
		if(sz[U]>sz[V]) swap(U,V);
		id[U] = V;
		sz[V] += sz[U];
	}
}

int main(){
	cin>>n>>k;
	for(int i = 1;i <= n;i++){
		for(int j = 1;j <= n;j++){
			cin>>a[i][j];
		}
	}
	reset(2*n);
	for(int x = 1;x <= n;x++){
		for(int y = x+1;y <= n;y++){
			bool flag = 1;
			for(int i = 1;i <= n;i++){
				if(a[x][i]+a[y][i]>k) flag = 0;
			}
			if(flag) unite(x,y);
			flag = 1;
			for(int i = 1;i <= n;i++){
				if(a[i][x]+a[i][y]>k) flag = 0;
			}
			if(flag) unite(x+n,y+n);
		}
	}
	ll ans = 1;
	for(int i = 1;i <= 2*n;i++){
		if(id[i]==i){
			for(int x = 1;x <= sz[i];x++){
				ans = ans*x%mod;
			}
		}
	}
	cout<<ans<<'\n';
}
```

---

### 题解 3：题解：AT_arc107_c [ARC107C] Shuffle Permutation

- 作者：pyz51（UID 1188369）
- 发布时间：2026-10-26 11:52
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/6emoscpt

可以发现，交换某一列的时候，同一列上的数的相对位置不变，所以对行没有影响。

那么行和列就是独立的。

其次，对于 $3$ 行 $i,j,k$，如果 $i,j$ 可以交换，$i,k$ 可以交换，那么 $j,k$ 可以间接交换，过程如下。

$$
i,j,k \xrightarrow{\text{交换 }i,k} k,j,i \xrightarrow{\text{交换 }i,j} k,i,j \xrightarrow{\text{交换 }i,k} i,k,j
$$

所以可以使用并查集合并所有可以交换的行/列，每个集合（$S$）内部可以任意交换，则贡献为全排列 $|S|!$。

至于怎么找出可以合并的行/列，由于 $n$ 很小，所以直接暴力枚举行/列对，暴力检查。

---

### 题解 4：题解：AT_arc107_c [ARC107C] Shuffle Permutation

- 作者：jycjycjyc（UID 1332272）
- 发布时间：2026-10-26 11:50
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/orz9lmg2

拿到这个题，我们就会发现一件事：行的交换不会影响列的交换，列的交换也不会影响行的交换。

形式化地：定义交换二元组为 $(x,y)$，其意义为将第 $x$ 行/列与第 $y$ 行/列交换。设在初始局面中，行的交换二元组集合为 $S_1$，列的交换二元组集合为 $S_2$。那么，行与列的交换二元组集合，都不会随着对方类型的交换而改变。

这是容易证明的。因为我们并没有改变某行/某列所有数组成的集合。

所以我们只需要对行和列分别统计答案，最后乘起来就行了。

那么怎么统计答案？

以行与行之间的交换为例子，我们把交换二元组看做两个点 $x,y$ 之间的一条边 $(x,y)$，连完所有的边之后整个图会形成若干个联通块。设共有 $k(1 \leq k \leq n)$ 个联通块，它们的大小分别为 $s_1,s_2,\cdots,s_k$。那么最终，行的可能方案数就是

$$
\prod_{i=1}^k s_i!
$$

这是因为，并不是只有完全图才能搞出全排列这种东西。

举个例子。以交换二元组集合为 $\{(1,2),(1,3)\}$ 为例，初始局面为 $\{1,2,3\}$，手膜一下即可发现，我们可以把所有的全排列都搞出来。

那么就做完了，我们只需要对行交换和列交换分别维护一个并查集，去 ``merge`` 并查联通快大小即可。

:::success[AC code]
```cpp line-numbers
#include<bits/stdc++.h>
#define int long long
using namespace std;
constexpr int N = 51,mod = 998244353;
int n,k,a[N][N],fact[N],inv[N];
inline int qpow(int base,int e){
    int res = 1;
    while(e){
        if(e&1){
            res = res*base%mod;
        }
        base = base*base%mod;
        e>>=1;
    }
    return res;
}
void init(){
    fact[0] = 1;
    for(int i = 1;i<=n;++i){
        fact[i] = fact[i-1]*i%mod;
    }
}
struct DSU{
    int siz_dsu[N],fa_dsu[N];
    inline void init(){
        for(int i = 1;i<=n;++i){
            fa_dsu[i] = i;
            siz_dsu[i] = 1;
        }
    }
    inline int find(const int &x){
        return fa_dsu[x] == x?x:fa_dsu[x] = find(fa_dsu[x]);
    }
    inline bool merge(const int &x,const int &y){
        int rootx = find(x),rooty = find(y);
        if(rootx == rooty){
            return false;
        }
        if(siz_dsu[rootx]>siz_dsu[rooty]){
            swap(rootx,rooty);
        }
        fa_dsu[rootx] = rooty;
        siz_dsu[rooty]+=siz_dsu[rootx];
        return true;
    }
}col,row;
signed main(){
    ios::sync_with_stdio(false);
    cin.tie(0),cout.tie(0);
    cin >> n >> k;
    for(int i = 1;i<=n;++i){
        for(int j = 1;j<=n;++j){
            cin >> a[i][j];
        }
    }
    col.init(),row.init();
    for(int x = 1;x<=n;++x){
        for(int y = x+1;y<=n;++y){
            bool flag = true;
            for(int i = 1;i<=n;++i){
                if(a[x][i]+a[y][i]>k){
                    flag = false;
                    break;
                }
            }
            if(flag){
                col.merge(x,y);
            }
            flag = true;
            for(int i = 1;i<=n;++i){
                if(a[i][x]+a[i][y]>k){
                    flag = false;
                    break;
                }
            }
            if(flag){
                row.merge(x,y);
            }
        }
    }
    init();
    bitset<N>vis1,vis2;
    int res1 = 1,res2 = 1;
    for(int i = 1;i<=n;++i){
        if(!vis1.test(col.find(i))){
            vis1.set(col.find(i));
            res1 = res1*fact[col.siz_dsu[col.find(i)]]%mod;
        }
        if(!vis2.test(row.find(i))){
            vis2.set(row.find(i));
            res2 = res2*fact[row.siz_dsu[row.find(i)]]%mod;
        }
    }
    cout << res1*res2%mod;
    return 0;
}
```
:::

---

### 题解 5：题解：AT_arc107_c [ARC107C] Shuffle Permutation

- 作者：bilibili_bozi（UID 1045470）
- 发布时间：2026-06-02 15:16
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/1t8i62iw

## 题目破点
观察序列的两个操作，我们可以尝试在纸上模拟一下，发现执行一次 $1$ 操作然后执行 $2$ 操作与执行 $2$ 操作然后执行一次 $1$ 操作的结果是一样的。
## 解题思路
  通过突破点，我们可以将两个操作分开，也就是行与列操作分开，我们接下来都暂时只考虑列。因为交换是没有先后顺序的，而且可以传递，如果 $A$ 与 $B$ 可以交换 $A$ 与 $C$ 可以交换，所以推出 $B$ 与 $C$ 也可以交换。就这样我们可以把可以交换的列变为一个个集合，然后每个集合内的所有列都可以在集合内随意交换，如果某集合大小为 $x$ 此集合的排列方式有 $x!$ 种。至于集合，我们看到合并集合类似问题，我们可以想到并查集或者复杂集合使用启发式合并。很显然，我们这道题只需要注重列的编号集合，所以使用简单的并查集就可以完成。


最后我们回到行和列，因为行列互不干扰，所以每一种列的方案与任意行的方案都可以组成最终矩阵所以我们只需要将行与列的答案相乘就得到了最终答案。
## 代码实现
```cpp
#include<bits/stdc++.h>
using namespace std;
const long long mod=998244353;//取模 
long long ans=1,//总答案记录，相乘初始设计为1 
d[505],//按秩合并记录大小，优化时间还方便算阶乘 
jie[505];//阶乘预处理
int n,m,//题目的输入
z[505][505],//初始矩阵
f[505];//并查集祖先 
vector<int> v;//每个节点的祖先 
vector<int> s;//辅助v去重 
//==========题目操作判断部分==========
bool cheek1(int i,int j){//一操作检查及行 
	for(int k=1;k<=n;k++){
		if(z[i][k]+z[j][k]>m)return 0;
	}
	return 1;
}
bool cheek2(int i,int j){//二操作检查及列 
	for(int k=1;k<=n;k++){
		if(z[k][i]+z[k][j]>m)return 0;
	}
	return 1;
}
//==========并查集部分==========
void init(){//并查集初始化 
	jie[0]=1;//单独写外面初始化更好，但是作者很懒，直接找一个函数带里面 
	for(int i=1;i<=n;i++){
		f[i]=i;d[i]=1;//初始：父节点为自己，集合大小为1 
		jie[i]=jie[i-1]*i%mod;
	}
}
int find(int x){//路径压缩并查集 
	if(f[x]==x)return x;
	return f[x]=find(f[x]);
}
void merge(int x,int y){
	x=find(x);y=find(y);
	if(x==y)return;
	if(d[x]<d[y])swap(x,y);
	f[y]=x;
	d[x]+=d[y];
	d[y]=0;
}
//==========主函数实现==========
int main(){
	//==========输入部分==========
	cin>>n>>m;
	for(int i=1;i<=n;i++){
		for(int j=1;j<=n;j++){
			cin>>z[i][j];
		}
	}
	//==========行的计算==========
	init();//初始化 
	for(int i=1;i<=n;i++){
		for(int j=i+1;j<=n;j++){//n^2建立集合 
			if(cheek1(i,j))merge(i,j);//唯一与列的不同判断 
		}
	}
	v.clear();//清空不重要本身清空了，只是方便复制粘贴（懒ZZZ...） 
	s.clear();//清空不重要本身清空了，只是方便复制粘贴（懒ZZZ...）
	for(int i=1;i<=n;i++)v.push_back(find(i));//存储所有的祖先点，方便统一计算集合大小阶乘 
	sort(v.begin(),v.end());//排序方便去重 
	s.push_back(v[0]);//第一个特殊处理 
	for(int i=1;i<v.size();i++){//剩下的不一样的放入 
		if(v[i]!=v[i-1])s.push_back(v[i]);
	}
	for(int i:s){//记录答案 
		ans=ans*jie[d[i]]%mod;
	}
	//==========列的计算==========
	//与上面只有建立集合不同 
	init();//清空行的并查集 
	for(int i=1;i<=n;i++){
		for(int j=i+1;j<=n;j++){//n^2建立集合 
			if(cheek2(i,j))merge(i,j);//唯一与行的不同判断 
		}
	}
	v.clear();//这次必须要，要清空行计算过的 
	s.clear();//这次必须要，要清空行计算过的
	for(int i=1;i<=n;i++)v.push_back(find(i));//存储所有的祖先点，方便统一计算集合大小阶乘 
	sort(v.begin(),v.end());//排序方便去重 
	s.push_back(v[0]);//第一个特殊处理 
	for(int i=1;i<v.size();i++){//剩下的不一样的放入 
		if(v[i]!=v[i-1])s.push_back(v[i]);
	}
	for(int i:s){//记录答案 
		ans=ans*jie[d[i]]%mod;
	}
	cout<<ans;
	return 0;
}
/*
懒的前提是代码正确
作者写的可能有点长
肯定有大佬写的更短
但是作者只相信必AC 
*/ 
```

---

### 题解 6：AT_arc107_c [ARC107C] Shuffle Permutation 题解

- 作者：_Spectator_（UID 523641）
- 发布时间：2024-10-22 10:57
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/ze1lga1n

[可能更好的食用体验](/article/ze1lga1n) $|$ 
[题目传送门](/problem/AT_arc107_c) $|$ 
[我的其他题解](/user/523641#article.2)

------------

### ${\color{#00CD00}\text{思路}}$

显然，如果两行可以交换，那么无论如何交换列，这两行都可以交换。也就是说，**行的操作不影响列的操作，列的操作也不影响行的操作**。

那么我们就只考虑行的操作，列的操作同理。

稍微思考一下可以发现，如果 $a,b$ 可以交换且 $b,c$ 可以交换，那么相当于 $a,c$ 也可以交换。交换方式是这样的：$[a,b,c]\xrightarrow{\text{交换}\ a,b}[b,a,c]\xrightarrow{\text{交换}\ b,c}[c,b,a]$。

注意到 $n\le 50$，我们可以先 $O(n^3)$ 预处理哪些行是可以交换的，同时将它们在一个**并查集**中合并。由上面的结论可得，在并查集中连通的行两两都可以交换。那么设这一个连通块的大小为 $s$，对答案的贡献就是 $s!$。最终的答案就是所有连通块的贡献的乘积。

------------

### ${\color{#00CD00}\text{代码}}$

```cpp
#include <bits/stdc++.h>
#define rep(i, a, b) for(int i=a; i<=b; i++)
using namespace std;
const int N = 5e2 + 5, Mod = 998244353;
long long n, m, ans = 1;
int a[N][N], js1[N], js2[N];
struct DSU{ //并查集 
	int f[N]; DSU(int n){rep(i, 1, n) f[i] = i;}
	void merge(int x, int y){f[find(x)] = find(y);}
	int find(int x){return f[x] == x ? x : f[x] = find(f[x]);}
};
int fac[N];
void init(int n){ //预处理阶乘 
	fac[0] = 1;
	rep(i, 1, n) fac[i] = 1ll * fac[i-1] * i % Mod;
}
signed main(){
	ios::sync_with_stdio(false), cin.tie(nullptr);
	cin >> n >> m; init(n);
	rep(i, 1, n) rep(j, 1, n) cin >> a[i][j];
	DSU sr(n), sc(n); //开 2 个并查集，分别处理行和列 
	rep(i, 1, n) rep(j, i+1, n){ //O(n^3) 预处理哪些行/列可以交换 
		bool flag1 = 1, flag2 = 1;
		rep(k, 1, n){
			if(a[i][k] + a[j][k] > m) flag1 = 0;
			if(a[k][i] + a[k][j] > m) flag2 = 0;
		}
		if(flag1) sr.merge(i, j); //如果可以交换，在并查集中合并 
		if(flag2) sc.merge(i, j);
	}
	rep(i, 1, n) js1[sr.find(i)]++, js2[sc.find(i)]++; //统计每个连通块的大小 
	rep(i, 1, n){ //统计答案 
		ans = ans * fac[js1[i]] % Mod;
		ans = ans * fac[js2[i]] % Mod;
	}
	cout << ans;
	return 0;
}
```

---

### 题解 7：洛谷 AT_arc107_c [ARC107C] Shuffle Permutation 题解

- 作者：MinimumSpanningTree（UID 398152）
- 发布时间：2024-10-22 11:23
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/ozbalagf

[题目链接](https://www.luogu.com.cn/problem/AT_arc107_c)

观察发现，两种操作是不会互相影响的。做了一次行交换之后，再做列交换时两列的任何对应数的和不变。所以我们考虑分别计算行交换和列交换的方案数再相乘。

下面以行为例讲解，列是同理的。可以二重循环枚举可以交换的两行，再一重循环判断是否可以交换。我们知道，当第 $i$ 行和第 $j$ 行可以交换，第 $j$ 行和第 $k$ 行可以交换时，第 $i$ 行和第 $k$ 行也可以交换。为了保证答案不重不漏，可以把一些所有能够互通的的行放到一个集合里，于是我们可以使用并查集来维护，最后计算方案数。

时间复杂度 $O(n^3)$，记得做完行之后清空数组再计算列。

```cpp
#include<iostream>
#include<cstdio>
#include<cstring>
using namespace std;
typedef long long ll;
const int N=510;
const int MOD=998244353;
int n,m,a[N][N],fa[N],cnt[N];
ll fac[N]={0,1},ans=1;
bool check_hang(int x,int y)
{
    for(int i=1;i<=n;i++)
    {
        if(a[x][i]+a[y][i]>m) return false;
    }
    return true;
}
bool check_lie(int x,int y)
{
    for(int i=1;i<=n;i++)
    {
        if(a[i][x]+a[i][y]>m) return false;
    }
    return true;
}
int set_find(int x)
{
	return x==fa[x]?x:fa[x]=set_find(fa[x]);
}
void set_merge(int x,int y)
{
	int gx=set_find(x),gy=set_find(y);
	if(gx!=gy) fa[gx]=gy;
}
int main()
{
	memset(a,0x3f,sizeof a);
	scanf("%d%d",&n,&m);
	for(int i=2;i<=500;i++) fac[i]=(fac[i-1]*i)%MOD;
    for(int i=1;i<=n;i++) fa[i]=i;
	for(int i=1;i<=n;i++)
	{
		for(int j=1;j<=n;j++) scanf("%d",&a[i][j]);
	}
	for(int i=1;i<=n;i++)
	{
        for(int j=i+1;j<=n;j++)
		{
            if(check_hang(i,j)) set_merge(i,j);
        }
    }
    for(int i=1;i<=n;i++) cnt[set_find(i)]++;
    for(int i=1;i<=n;i++)
	{
		if(cnt[i]) ans=(ans*fac[cnt[i]])%MOD;
	}
	for(int i=1;i<=n;i++) fa[i]=i,cnt[i]=0;
	for(int i=1;i<=n;i++)
	{
        for(int j=i+1;j<=n;j++)
		{
            if(check_lie(i,j)) set_merge(i,j);
        }
    }
    for(int i=1;i<=n;i++) cnt[set_find(i)]++;
    for(int i=1;i<=n;i++)
	{
		if(cnt[i]) ans=(ans*fac[cnt[i]])%MOD;
	}
	printf("%lld\n",ans);
	return 0;
}
```

---

### 题解 8：AT_arc107_c [ARC107C] Shuffle Permutation 题解

- 作者：Copyright_C（UID 498837）
- 发布时间：2024-07-31 14:17
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/4vtkupq1

上来先看题：又是一道 $998244353$……

不过再一看数据范围：$n\le50$，~~这不是标准乱搞么~~。我们仔细观察这个题，首先我们知道，**如果有 $\boldsymbol x$ 行（列）可以交换，那么它们会给答案有 $\boldsymbol{x!}$ 的贡献**。我们又发现，行的方案数和列的方案数是互不影响的。所以这题看似 $998244353$，实际上就是很简单的计数。

接下来看怎么统计。我们重点是要知道**能相互交换的行（列）数**。既然数据这么水，对于任意两行（列）能否交换我们直接暴力 $O(n^3)$ 求即可。我们发现若 $a,b$ 两行能交换，$b,c$ 两行能交换，那么 $a,b,c$ 三行都能交换。所以就很自然地并查集处理。然后这题就做完了。

```cpp
#define int long long
using namespace std;

constexpr int MAXN = 55, MOD = 998244353;
int n, K, a[MAXN][MAXN];
int ans = 1, fac[MAXN];
int f[MAXN], cnt[MAXN], fx, fy;

void init() {
	fac[0] = 1;
	for (int i = 1; i < MAXN; i++) fac[i] = fac[i - 1] * i % MOD;
}

int find(int x) {
	if (f[x] != x) f[x] = find(f[x]);
	return f[x];
}

signed main() {
	init();
	scanf("%lld%lld", &n, &K);
	for (int i = 1; i <= n; i++) for (int j = 1; j <= n; j++) scanf("%lld", &a[i][j]);
	iota(f + 1, f + n + 1, 1);
	fill(cnt + 1, cnt + n + 1, 1);
	for (int i = 1; i <= n; i++)
		for (int j = i + 1; j <= n; j++) {
			for (int x = 1; x <= n; x++) if (a[i][x] + a[j][x] > K) goto fu;
			fx = find(i), fy = find(j);
			if (fx != fy) f[fy] = fx, cnt[fx] += cnt[fy];
			fu:;
		}
	for (int i = 1; i <= n; i++) if (f[i] == i) ans = ans * fac[cnt[i]] % MOD;
	iota(f + 1, f + n + 1, 1);
	fill(cnt + 1, cnt + n + 1, 1);
	for (int i = 1; i <= n; i++)
		for (int j = i + 1; j <= n; j++) {
			for (int x = 1; x <= n; x++) if (a[x][i] + a[x][j] > K) goto gu;
			fx = find(i), fy = find(j);
			if (fx != fy) f[fy] = fx, cnt[fx] += cnt[fy];
			gu:;
		}
	for (int i = 1; i <= n; i++) if (f[i] == i) ans = ans * fac[cnt[i]] % MOD;
	cout << ans << '\n';

	return 0;
}
```

---

### 题解 9：[ARC107C] Shuffle Permutation 题解

- 作者：YBaggio（UID 507534）
- 发布时间：2022-12-26 11:06
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/flqcq05i

### 题意
看题面翻译，十分清楚。

[传送门](https://www.luogu.com.cn/problem/AT_arc107_c)
## 1.分析
首先我们看到这两个交换的操作，分别定义为操作1和操作2。我们观察可以发现无论进行什么操作，原来同一列的元素操作完之后还是同一列，也就是说，对**行的操作不会影响列的操作的进行**，同理对**列的操作不会影响行的操作的进行**。

转眼一看数据范围：$n \le 50$ 基本可以确定是~~乱搞了~~。
## 2.思路
得到以上的结论后，我们可以将行与列分开考虑，即只操作行的答案乘上只操作列的答案就是最终的答案。
#### 如何求只操作行（列）的答案呢？
我们可以暴力 $O(n^2)$ 枚举任意2行，然后暴力判断它能否互相交换。

现在我们可以发现一个事情：**如果第A行和B行可以互相交换，B行和C行可以互相交换，则A行和C行显然也可以间接互相交换**。于是我们设若干个行构成的集合（满足集合中每个行都可以互相直接或间接交换）为一个块。那么一个块中的行由于都可以互相交换，所以共有“数量的阶乘的阶乘”种排列方式。最后将所有块的排列方式乘起来就是只操作行的答案，我们。

用同样的方式我们可以求出只操作列的答案。
## 3.代码（有注释）
```cpp
#include<bits/stdc++.h>
#define Mod 998244353
using namespace std;
const int maxn=55;
int n,k,a[maxn][maxn],f[maxn],siz[maxn];
long long ans=1,jc[maxn];
int find(int x){
    if(x==f[x])return x;
    else return f[x]=find(f[x]);
}
bool ck1(int x,int y){//检查两行是否可以互相直接交换
    for(int i=1;i<=n;i++)
        if(a[x][i]+a[y][i]>k)
            return false;
    return true;
}
bool ck2(int x,int y){//检查两列是否可以互相直接交换
    for(int i=1;i<=n;i++)
        if(a[i][x]+a[i][y]>k)
            return false;
    return true;
}
void init(){
    jc[1]=1;
    memset(siz,0,sizeof(siz));
    for(int i=2;i<=maxn;i++)jc[i]=(jc[i-1]*i)%Mod;//预处理阶乘
    for(int i=1;i<=n;i++)f[i]=i;
    return;
}
void solve(){
    init();
    for(int i=1;i<=n;i++){//求行的块
        for(int j=i+1;j<=n;j++){
            if(ck1(i,j)){
//如果一个行与块中的任意一个行可以互相交换那么它必然可以和块中的任
//意行交换
                int fx=find(i),fy=find(j);
                f[fy]=fx;
            }
        }
    }
    for(int i=1;i<=n;i++)siz[find(i)]++;
    for(int i=1;i<=n;i++)if(siz[i])ans=(ans*jc[siz[i]])%Mod;
    init();
    for(int i=1;i<=n;i++){//求列的块
        for(int j=i+1;j<=n;j++){
            if(ck2(i,j)){
                int fx=find(i),fy=find(j);
                f[fy]=fx;
            }
        }
    }
    for(int i=1;i<=n;i++)siz[find(i)]++;
    for(int i=1;i<=n;i++)if(siz[i])ans=(ans*jc[siz[i]])%Mod;
    return;
}
int main(){
    ios::sync_with_stdio(false);
    std::cin.tie(0);std::cout.tie(0);
    cin>>n>>k;
    memset(a,127,sizeof(a));
    for(int i=1;i<=n;i++){
        for(int j=1;j<=n;j++){
            cin>>a[i][j];
        }
    }
    solve();
    cout<<ans<<endl;
    return 0;
}
```

---

### 题解 10：题解：AT_arc107_c [ARC107C] Shuffle Permutation

- 作者：sonny2011（UID 1438493）
- 发布时间：2026-10-26 13:35
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/p48xgt0z

首先行列互不影响，那么直接拆开算。

枚举两行，如果能交换，那么连边，可知能交换这个东西具有传递性，那么在同一联通块内的一定可以随便排，那么预处理阶乘即可。

时间复杂度 $O(n^3)$。
### AC Code
```cpp
#include<bits/stdc++.h>
using namespace std;
#define ll long long
#define uni unsigned int
#define ull unsigned long long
#define lll __int128
#define ld long double
#define pb push_back
#define mk make_pair
#define ppcnt __builtin_popcount
const ll mod=998244353;
bool ST;
ll read()
{
    ll k=0,f=1;char c=getchar();
    while(c<'0'||c>'9'){if(c=='-')f=-1;c=getchar();}
    while(c>='0'&&c<='9')k=k*10+c-'0',c=getchar();
    return k*f;
}
void write(string s){for(char c:s)putchar(c);}
int St[100],Top;
void write(int x)
{
    if(x==0){putchar('0');return;}
    if(x<0)putchar('-'),x=-x;
    Top=0;while(x)St[++Top]=x%10,x/=10;
    while(Top)putchar('0'+St[Top--]);
}
void write(ll x)
{
    if(x==0){putchar('0');return;}
    if(x<0)putchar('-'),x=-x;
    Top=0;while(x)St[++Top]=x%10,x/=10;
    while(Top)putchar('0'+St[Top--]);
}
ll fac[60];
int n,k,a[60][60];
vector<int> g[60];
bool vis[60];
int sz[60];
void dfs(int x,int fa)
{
    vis[x]=1;
    sz[x]=1;
    for(int y:g[x])
    {
        if(vis[y])continue;
        dfs(y,x);
        sz[x]+=sz[y];
    }
}
bool ED;
int main()
{
    std::ios::sync_with_stdio(false);cin.tie(0);cout.tie(0);
    fac[0]=1;
    for(int i=1;i<=50;++i)fac[i]=fac[i-1]*i%mod;
    n=read(),k=read();
    for(int i=1;i<=n;++i)for(int j=1;j<=n;++j)a[i][j]=read();
    ll ans=1;
    for(int i=1;i<=n;++i)
    {
        for(int j=i+1;j<=n;++j)
        {
            bool flag=1;
            for(int x=1;x<=n;++x)if(a[i][x]+a[j][x]>k)flag=0;
            if(flag)
            {
                g[i].pb(j);
                g[j].pb(i);
            }
        }
    }
    for(int i=1;i<=n;++i)
    {
        if(!vis[i])
        {
            dfs(i,0);
            ans=ans*fac[sz[i]]%mod;
        }
    }
    for(int i=1;i<=n;++i)g[i].clear();
    memset(vis,0,sizeof(vis));
    memset(sz,0,sizeof(sz));
    for(int i=1;i<=n;++i)
    {
        for(int j=i+1;j<=n;++j)
        {
            bool flag=1;
            for(int x=1;x<=n;++x)if(a[x][i]+a[x][j]>k)flag=0;
            if(flag)
            {
                g[i].pb(j);
                g[j].pb(i);
            }
        }
    }
    for(int i=1;i<=n;++i)
    {
        if(!vis[i])
        {
            dfs(i,0);
            ans=ans*fac[sz[i]]%mod;
        }
    }
    write(ans);
    cerr<<"\ntime used: "<<1.0*clock()/CLOCKS_PER_SEC*1000<<"ms\n";
    cerr<<"memory used: "<<abs(&ST-&ED)/1024.0/1024.0<<"mb";
    return 0;
}
```

---

### 题解 11：题解：AT_arc107_c [ARC107C] Shuffle Permutation

- 作者：clarinet_pht（UID 1128474）
- 发布时间：2026-06-02 14:59
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/cm9mkz1a

## 题解：AT_arc107_c [ARC107C] Shuffle Permutation
模拟赛遇到的题。
### 题目大意
给出一个由 $1$ 到 $n^2$ 填充的 $n\times n$ 的矩阵，对于任意两列或两行，只要对应位置的元素相加小于 $m$，就可以交换这两行，否则不行。问最终可以得到多少种不同的矩阵。
### 思路
首先，因为没有相同的元素，所以不同的操作得到的应该是不同的矩阵。

然后，通过观察样例可以发现，每次我们交换两行或两列，不影响元素的对应关系，如下。

$\begin{bmatrix}1&2&3\\4&5&6\\7&8&9\end{bmatrix}\to\begin{bmatrix}7&8&9\\4&5&6\\1&2&3\end{bmatrix}$

在这个变换中，可以发现，虽然我们交换了第一行和第三行，但 $1$ 在列的交换中仍然是对应 $2$ 和 $3$ 不变的。

所以我们可以将行的交换和列的交换分开处理。

之后考虑如何得到答案。还是原来的矩阵，令第一行表示为 $a$，第二行为 $b$，第三行为 $c$。若 $a$ 和 $b$ 能够交换，$a$ 和 $c$ 能够交换，则 $b$ 和 $c$ 同样可以交换。发散一下，将可以交换看作连边，则在每一个连通块中所有的行都可以互相交换。若第 $i$ 个连通块中共有 $x_i$ 行，则最终可以交换出 $A_{x_i}^{x_i}$ 种可能。因为每个连通块互不干扰，故最终答案为 $\prod\limits_{i=1}^{tot} A_{x_i}^{x_i}$。

列同理，最终答案就是行的答案乘上列的答案。

最后考虑时间复杂度，其中求每行每列能否相连，为 $\Theta(n^3)$，单词并查集维护连通块为 $\Theta(\log_2n)$，总体为约为 $\Theta(n^2(n+\log_2n))$。

### 代码
感觉自己讲的不像人话，还是对照代码感性理解一下吧。
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;

const int N=5e2+10,mod=998244353;
int n,m,a[N][N],fa1[N],fa2[N],jc[N],sz1[N],sz2[N];
int fid1(int x){return fa1[x]==x?x:fa1[x]=fid1(fa1[x]);}//行的并查集
int fid2(int x){return fa2[x]==x?x:fa2[x]=fid2(fa2[x]);}//列的并查集
signed main()
{
	ios::sync_with_stdio(0);
	cin.tie(0);
	cout.tie(0);
	cin>>n>>m;
	jc[0]=1;
	for(int i=1;i<=n;i++)
		jc[i]=jc[i-1]*i%mod;//预处理阶乘
	for(int i=1;i<=n;i++)
		for(int j=1;j<=n;j++)
			cin>>a[i][j];
	for(int i=1;i<=n;i++)
		fa1[i]=fa2[i]=i,sz1[i]=sz2[i]=1;
	for(int i=1;i<n;i++)
		for(int j=i+1;j<=n;j++)
		{
			int f=0;
			for(int k=1;k<=n;k++)
				if(a[i][k]+a[j][k]>m)
				{
					f=1;
					break;
				}
			if(!f)
			{
				int x=fid1(fa1[i]),y=fid1(fa1[j]);
				if(x!=y)
					fa1[y]=x,sz1[x]+=sz1[y];//合并连通块
			}
		}
	for(int i=1;i<n;i++)
		for(int j=i+1;j<=n;j++)
		{
			int f=0;
			for(int k=1;k<=n;k++)
				if(a[k][i]+a[k][j]>m)
				{
					f=1;
					break;
				}
			if(!f)
			{
				int x=fid2(fa2[i]),y=fid2(fa2[j]);
				if(x!=y)
					fa2[y]=x,sz2[x]+=sz2[y];//同理
			}
		}
	int sum1=1,sum2=1;
	for(int i=1;i<=n;i++)
	{
		if(fa1[i]==i)
			sum1=sum1*jc[sz1[i]]%mod;
		if(fa2[i]==i)
			sum2=sum2*jc[sz2[i]]%mod;
	}
	cout<<sum1*sum2%mod<<"\n";
	return 0;
}
```

---

### 题解 12：题解：AT_arc107_c [ARC107C] Shuffle Permutation

- 作者：OrangeJuice9（UID 936554）
- 发布时间：2026-06-02 14:23
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/6joe5jq1

还是比较水的。
### 思路
我们可以看出，对于每一次交换操作，它是不会改变其他的要求的。  
也就是说，每个交换都是相互独立的。  
因为这个矩阵里没有相同的元素，所以我任意进行一次交换，两个矩阵都是不同的。  
我们还需要明白一个性质：如果 $a$ 可以和 $b$ 交换，$b$ 可以和 $c$ 交换，那么 $a$ 和 $c$ 也是可以互换的。  
因此，我们可以使用并查集，维护哪些数可以相互转换。  
那么对于每个集合来说，它的总方案数就是它所包含元素 个数的阶乘。最后在把它们相乘即可。  
### code
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int mod=998244353;
int n,m,a[502][502],ans=1,fa[502],f[502],siz[502];
int fid(int x)
{
	if(fa[x]!=x) fa[x]=fid(fa[x]);
	return fa[x];
}
void rzgz(int u,int v)
{
	int x=fid(u),y=fid(v);
	if(x!=y) fa[x]=y,siz[y]+=siz[x];
}
signed main()
{
	ios::sync_with_stdio(0);
	cin.tie(0),cout.tie(0);
	cin>>n>>m;
	f[0]=1;
	for(int i=1;i<=n;i++)
	{
		f[i]=f[i-1]*i%mod;
		for(int j=1;j<=n;j++)
			cin>>a[i][j];
	}
	for(int i=1;i<=n;i++)
	{
		siz[i]=1;
		fa[i]=i;
		for(int j=1;j<i;j++)
		{
			bool q=0;
			for(int k=1;k<=n;k++)
			{
				if(a[i][k]+a[j][k]>m)
				{
					q=1;
					break;
				}
			}
			if(!q) rzgz(i,j);
		}
	}
	for(int i=1;i<=n;i++)
		if(i==fid(i)) ans=ans*f[siz[i]]%mod;
	for(int i=1;i<=n;i++)
	{
		siz[i]=1;
		fa[i]=i;
		for(int j=1;j<i;j++)
		{
			bool q=0;
			for(int k=1;k<=n;k++)
			{
				if(a[k][i]+a[k][j]>m)
				{
					q=1;
					break;
				}
			}
			if(!q) rzgz(i,j);
		}
	}
	for(int i=1;i<=n;i++)
		if(i==fid(i)) ans=ans*f[siz[i]]%mod;
	cout<<ans;
	return 0;
}
```

---

