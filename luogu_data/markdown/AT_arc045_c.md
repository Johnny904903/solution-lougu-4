# AT_arc045_c [ARC045C] エックスオア多橋君

- 难度：提高+/省选−（difficulty=4）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：262144 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc045_c

## 题目描述

### 题意简述

有一棵 $N$ 个点的树，每条边上有边权，给定整数 $X$，求树上点对 $\left(a,b\right)\left(1\le a<b\le N\right)$ 的个数，使得 $a$ 到 $b$ 的简单路径上边权的异或和等于 $X$。

## 输入格式

第一行两个整数 $N,X$。

之后 $N-1$ 行每行三个整数 $x,y,c$，表示 $x$ 与 $y$ 间有一条边权为 $c$ 的边。

数据保证为一棵树。

## 输出格式

一个整数表示答案（记得换行）。

## 样例

### 样例输入 #1

```text
6 7
1 2 5
2 3 3
3 4 6
2 5 2
5 6 7
```

### 样例输出 #1

```text
3
```

### 样例输入 #2

```text
6 3
1 2 1
2 3 3
3 4 2
4 5 3
4 6 1
```

### 样例输出 #2

```text
4
```

### 样例输入 #3

```text
10 1
9 10 1
6 10 1
5 2 1
8 6 1
4 5 1
7 6 0
3 8 0
3 1 1
8 2 0
```

### 样例输出 #3

```text
25
```

## 提示

$1\le N\le10^5,0\le X\le10^9,1\le x_i,y_i\le N,0\le c_i\le10^9$。

[Y204335](https://www.luogu.com.cn/user/360974)翻译

## 题解（共 5 篇，已抓取 5 篇）

### 题解 1：AT_arc045_c [ARC045C] エックスオア多橋君题解

- 作者：Y204335（UID 360974）
- 发布时间：2024-10-23 07:52
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/dvk5feie

# \[ARC045C] エックスオア多橋君

## 题目大意

有一棵 $N$ 个点、有边权的树，给定 $X$，求 $a$ 到 $b$ 的简单路径上边权的异或和等于 $X$ 的点对 $\left(a,b\right)$ 的个数。

## 题目分析

直接算两点路径上的异或和比较难处理，可以考虑将其转化为方便处理的形式，可以记录每个点**到根节点的异或和** $w$，这样 $a,b$ 两点路径上的异或和就等于 $w_a\operatorname{xor}w_b$（两点 lca 以上的部分会直接异或消掉），用哈希表存一下每种 $w$ 的个数，之后对每个点的 $w_i$ 将其异或 $X$ 得到合法的另一个点的 $w_j$，再在哈希表上查 $w_j$ 的个数，统计即可。

时间复杂度 $O\left(n\right)$。

注意一条路径会被算两遍，所以答案要除二，并且当 $w_i\operatorname{xor}X=w_i$ 时，会把自己也算上，要记得减去。

## 代码

```cpp
#include <bits/stdc++.h>
#define ll long long
#define fir first
#define sec second
using namespace std;
const int N = 1e5 + 10;
int n, x;
ll w[N], ans;
vector<pair<int, ll>> e[N];
unordered_map<ll, int> ma;
void dfs(int nw, int fa, ll w)
{
    ::w[nw] = w;
    ma[w]++;
    for (auto i : e[nw]) {
        if (i.fir == fa)
            continue;
        dfs(i.fir, nw, w ^ i.sec);
    }
}
int main()
{
    ios::sync_with_stdio(0);
    cin.tie(nullptr);
    cin >> n >> x;
    for (int i = 1; i <= n - 1; i++) {
        int x, y, c;
        cin >> x >> y >> c;
        e[x].push_back({ y, c });
        e[y].push_back({ x, c });
    }
    dfs(1, 0, 0);
    for (int i = 1; i <= n; i++) {
        ans += ma[w[i] ^ x];
        if ((w[i] ^ x) == w[i])
            ans--;
    }
    ans /= 2;
    cout << ans << '\n';
    return 0;
}
```

---

### 题解 2：题解：AT_arc045_c [ARC045C] エックスオア多橋君

- 作者：RainySoul（UID 654577）
- 发布时间：2024-10-23 07:58
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/4wz8cdw1

### 题意

给定一颗树，需要你求出有多少个点对 $(u,v)$ 满足 $u$ 到 $v$ 路径上的边权异或和为 $X$。注意 $(1,2)$ 和 $(2,1)$ 视为同一个点对。

### 思路

下面记 $(a,b)$ 两点之间的路径异或和为 $\text{path}(a,b)$。

如果你做过树上两点之间的路径异或和问题的话你可以轻松发现这题有一个很好用的结论：

固定 $1$ 为根节点，那么 $\text{path}(u,v)=\text{path}(1,u) \operatorname{xor} \text{path}(1,v)$。

简单的推导过程：因为 $\text{path}(1, \operatorname{LCA}(u,v))$ 这一段被两次异或直接抵消掉了，所以 $\text{path}(1,u) \operatorname{xor} \text{path}(1,v)$ 就等于 $\text{path}(u, \operatorname{LCA}(u,v)) \operatorname{xor} \text{path}(v, \operatorname{LCA}(u,v))$ 即 $\text{path}(u,v)$。

有了这个结论之后此题的做法就呼之欲出了，`dfs` 预处理出 $1$ 到每个点的路径异或和，统计一下每个值出现过多少次，最后就可以 $O(n)$ 算了。

时间复杂度 $O(n)$。

另有一些细节详见代码注释。

AC code:

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N=100010;
struct zyx{
	int to,w;
};
int n,x,d[N];
unordered_map<int,int> cnt;
vector<zyx> e[N];
inline int read(){
	int x=0,f=1;
	char c=getchar();
	while(c<'0'||c>'9'){
		if(c=='-')f=-1;
		c=getchar();
	}
	while(c>='0'&&c<='9'){
		x=x*10+c-'0';
		c=getchar();
	}
	return x*f;
}
void dfs(int now,int fa,int dis){
	d[now]=dis;
	cnt[dis]++;//记录每个 dis 值出现次数 
	for(int i=0;i<e[now].size();i++){
		int to=e[now][i].to,w=e[now][i].w;
		if(to!=fa){
			dfs(to,now,dis^w);
		}
	}
}
signed main(){
	n=read(),x=read();
	for(int i=1;i<n;i++){
		int u=read(),v=read(),w=read();
		e[u].push_back((zyx){v,w});
		e[v].push_back((zyx){u,w});
	}
	dfs(1,0,0);
	int ans=0;
	for(int i=1;i<=n;i++){
		ans+=cnt[d[i]^x];
		if((d[i]^x)==d[i])ans--;//此处要注意去除 (u,u) 这样的点对
		// == 的优先级高于 ^，记得打括号 
	}
	cout<<ans/2<<'\n';//因为 (1,2) 和 (2,1) 都被计算过一遍，所以 ans/2 
	return 0;
}
```

---

### 题解 3：题解：AT_arc045_c [ARC045C] エックスオア多橋君

- 作者：haokai_luo（UID 1188089）
- 发布时间：2026-11-08 20:01
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/2ma5aujt

### **思路**

1. 维护一个前缀和数组 $sum_i$ 表示节点 $1$ 到 $i$ 的边权异或和。
2. 对于两个节点 $u,v$，因为 $a⊕a=0$ 所以节点 $u$ 到 $v$ 的路径异或和为 $sum_u ⊕ sum_v$。
3. 对于一个节点 $i$，要使它到一个节点的边权异或和为 $X$ 那么这个节点的 $sum$ 就是 $sum_i⊕X$。
4. 因为涉及二进制比较，考虑 01 字典树。
5. 维护一棵 01 字典树，将每个 $sum_i$ 插入到这棵树中，然后对于每个 $i$，查找 $sum_i⊕X$ 的数量即可，记得特判 $X=0$ 的情况，自己不能算。
6. 最后输出答案除 $2$ 即可（$u$ 到 $v$ 和 $v$ 到 $u$ 都算了一次）。
7. 时间复杂度：$O(n)$。

### **代码**

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
int n,X,u,v,w,ans,tot,t,t1,t2,cnt[5000005],sum[100005],trie[5000005][2];
vector<int> ve[100005],wi[100005];
void dfs(int x,int fa){
	for(int i=0;i<ve[x].size();i++){
		int tmp_v=ve[x][i];
		if(tmp_v==fa){
			continue;
		}
		sum[tmp_v]=(sum[x]^wi[x][i]);
		dfs(tmp_v,x);
	}
}
void insert(int x){
	u=0;
	for(int i=32;i>=0;i--){
		t=((x>>i)&1);
		if(!trie[u][t]){
			trie[u][t]=++tot;
		}
		u=trie[u][t];
	}
	cnt[u]++;
}
int query(int x){
	u=0;
	for(int i=32;i>=0;i--){
		t1=((x>>i)&1),t2=((X>>i)&1);
		if(t1==0&&t2==0){
			if(trie[u][0]){
				u=trie[u][0];
			}else{
				return 0;
			}
		}
		if(t1==0&&t2==1){
			if(trie[u][1]){
				u=trie[u][1];
			}else{
				return 0;
			}
		}
		if(t1==1&&t2==0){
			if(trie[u][1]){
				u=trie[u][1];
			}else{
				return 0; 
			}
		}
		if(t1==1&&t2==1){
			if(trie[u][0]){
				u=trie[u][0];
			}else{
				return 0;
			}
		}
	}
	return cnt[u];
}
signed main(){
	ios::sync_with_stdio(false);
	cin.tie(0),cout.tie(0);
	cin>>n>>X;
	for(int i=1;i<n;i++){
		cin>>u>>v>>w;
		ve[u].push_back(v);
		ve[v].push_back(u);
		wi[u].push_back(w);
		wi[v].push_back(w);
	}
	dfs(1,0);
	for(int i=1;i<=n;i++){
		insert(sum[i]);
	}
	for(int i=1;i<=n;i++){
		ans+=query(sum[i]);
		if(X==0){
			ans--;
		}
	}
	cout<<ans/2ll<<'\n';
	return 0;
} 
```

---

### 题解 4：[ARC045C] エックスオア多橋君

- 作者：Harekaze（UID 581199）
- 发布时间：2026-03-31 17:03
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/wb9jfuue

树上任意两点 $a,b$ 存在唯一路径，且异或具有可合并性，因此 $a,b$ 两点间路径异或和 $w(a,b)=w(lca,a)\oplus w(lca,b)$。

然后 $a\oplus b=c$，那么就有 $a=c\oplus b$，且 $a\oplus a=0$。

因此将上式替换为 $w(a,b)=w(1,a)\oplus w(1,b)$，即 $lca\to 1$ 这段路径上的权值重复消去。

因此计算 $w(lca,a)$ 便可以计算出 $w(lca,b)$，复杂度 $O(n\log n+m)$。

最后无序化有序答案减去一半，注意不要算重。

::::success[代码]
```cpp
#include<bits/stdc++.h>
using namespace std;
const int N=1e5+5;
int idx,h[N],f[N];long long ans;
struct node{int u,v,w,nxt;}e[2*N];
inline void add(int u,int v,int w){e[++idx]={u,v,w,h[u]},h[u]=idx;}
void dfs(int u,int fa)
{
	for(int i=h[u];i!=-1;i=e[i].nxt)
	{
		int v=e[i].v;
		if(v==fa)continue;
		f[v]=f[u]^e[i].w;
		dfs(v,u);
	}
}
int main()
{
	int n,x;
	scanf("%d%d",&n,&x);
	memset(h,-1,sizeof(h));
	for(int i=1;i<n;i++)
	{
		int x,y,c;
		scanf("%d%d%d",&x,&y,&c);
		add(x,y,c),add(y,x,c);
	}
	dfs(1,0);map<int,int>vis;
	for(int i=1;i<=n;i++)vis[f[i]]++;
	for(int i=1;i<=n;i++)ans+=vis[x^f[i]]-((x^f[i])==f[i]);
	printf("%lld\n",ans/2);
	return 0;
}
```

::::

---

### 题解 5：试图水一篇题解

- 作者：ImaginaryTree（UID 555345）
- 发布时间：2024-12-02 21:41
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/er1o6ikl

题意翻译的挺清楚的，就不翻译了。

我们考虑每条路径 $a\to b$ 上所有边权的异或和为 $d_a\oplus d_b$，其中 $\oplus$ 表示异或运算，$d_x$ 表示从根到 $x$ 路径上所有边的边权异或和。可通过 $d_{lca(x,y)}\oplus d_{lca(x,y)}=0$ 证明。

于是我们考虑跑一遍 dfs 求出所有 $d$ 值。答案统计时，用一个 `map` 统计出所有的 $d$ 值的出现次数，则一个点 $u$ 对答案的贡献即为 $cnt_{d_u\oplus k}$。累加所有贡献和即可。

远古时期写作，代码较为丑陋，就不放了。

---

