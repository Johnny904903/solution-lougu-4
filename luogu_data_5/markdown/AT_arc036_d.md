# AT_arc036_d [ARC036D] 偶数メートル

- 难度：提高+/省选−（difficulty=5）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：262144 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc036_d

## 题目描述

高桥君所在的国家有 $N$ 座城市，编号为 $1$ 到 $N$。初始时没有道路，于是国家准备修建几条连接不同城市的双向道路。

由于高桥君很喜欢偶数，所以在从一座城市到达另外一座城市时，即使绕远路，或者走同一条路多次，也要使得走的总距离为偶数。但是在走过一条路后，高桥君不会马上再走一遍这条路。

高桥君有时会指定两座不同的城市，问他是否能用上述方式从其中一座走到另外一座。

由于国家还在建设道路，因此在不同时间提出的相同问题可能有不同的答案。

## 输入格式

第一行两个整数 $N,Q(1\le N,Q\le 10^5)$，表示城市数量和操作数量。

接下来 $Q$ 行每行四个整数 $w,x,y,z(1\le w\le2,1\le x,y\le N,x\ne y,1\le z\le 10^5)$。

- $w=1$，表示国家在 $x$ 和 $y$ 两座城市中修了一条长度为 $z$ 的双向道路。
- $w=2$，表示高桥君询问城市 $x$ 和 $y$ 能否通过他的走路方式互相到达，保证此时 $z=1$。

注意：

- 相同的两座城市间可能有多条道路。
- 高桥君每次提问时，之前所有的道路都已建设完毕。

## 输出格式

对于每次高桥君的询问，若可行输出 ```YES```，否则输出 ```NO```。

by @[Larryyu](https://www.luogu.com.cn/user/475329)

## 样例

### 样例输入 #1

```text
5 9
1 1 2 3
1 1 3 2
1 3 5 5
2 1 5 1
2 2 5 1
1 2 4 4
1 1 4 6
2 1 5 1
2 3 5 1
```

### 样例输出 #1

```text
NO
YES
YES
YES
```

### 样例输入 #2

```text
5 7
1 1 2 3
1 2 4 4
1 5 3 1
2 1 3 1
2 5 3 1
1 3 1 2
2 3 4 1
```

### 样例输出 #2

```text
NO
NO
NO
```

### 样例输入 #3

```text
3 6
1 1 2 1
1 1 3 3
1 2 3 2
1 2 1 2
2 1 3 1
2 2 3 1
```

### 样例输出 #3

```text
YES
YES
```

## 题解（共 4 篇，已抓取 4 篇）

### 题解 1：题解：AT_arc036_d [ARC036D] 偶数メートル

- 作者：starowo（UID 1253524）
- 发布时间：2025-04-10 11:42
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/ed3kvusf

### 解题思路
看到两座城市是否联通且只与边权奇偶相关，考虑并查集。但是高桥只能走偶数的路程，所以需要一点技巧。

对于样例 1，我们可以构造一个这样的图（最终情况）：
![](https://cdn.luogu.com.cn/upload/image_hosting/bpdtagn8.png)

例如，对 $1\to2$，我们可以转化为 $1\to4\to2$。

那这样我们可以另外造一个图，根据边权的奇偶让它与原有的图相连，同时自己内部也相连（在下面给出解释）：
![](https://cdn.luogu.com.cn/upload/image_hosting/a1cwora0.png)
这里把原来奇边权的边拆开了，只留下偶边权的，$d+n$ 代表共有 $n$ 个节点的情况下节点 $d$ 的对应点。这里原节点与对应节点的边是奇边权的，对应节点与对应节点间是偶边权的。如果节点与节点间不能通过偶权边直达（如 $3\to5$）那么我们就考虑走对应节点。因为原节点与对应节点的边是奇边权，所以只要它们联通，就应该走了两次奇权边，变成了偶数。
### code

```cpp
#include<bits/stdc++.h>
using namespace std;
int N,Q,f[200001],w,x,y,z; //开两倍数组（因为还有对应节点）
int find(int x){ //并查集
	if (f[x]!=x) f[x]=find(f[x]);
	return f[x];
}
void add(int x, int y){ //建边
	x=find(x);
	y=find(y);
	f[x]=y;
}
int main(){
	ios::sync_with_stdio(false);
	cin.tie(0);
	cout.tie(0);
	cin>>N>>Q;
	for(int i=1;i<=2*N;i++) f[i]=i; //并查集初始化
	for(int i=1;i<=Q;i++){
		cin>>w>>x>>y>>z;
		if(w==1){
			if(z%2==1){ //奇权边
				add(x,y+N); //原节点与对应节点建边
				add(x+N,y);
			}
			else{ //偶权边
				add(x,y); //原节点与原节点建边
				add(x+N,y+N); //对应节点与对应节点建边
			}
		}
		else{
			if(find(x)==find(y)) puts("YES");
			else puts("NO");
		}
	}
	return 0;
}
```

---

### 题解 2：题解：AT_arc036_d [ARC036D] 偶数メートル

- 作者：zxh_qwq（UID 919709）
- 发布时间：2025-04-10 11:25
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/snc5ufdo

### AT_arc036_d 题解

看到奇偶性，再看到合并，一眼分奇偶点的并查集。

令 $c_u$ 为奇点，$c_{u+n}$ 为偶点，每次直接合并就行了。

当边 $u,v$ 的权值为奇数时，为了不让奇偶性改变，将 $c_u$ 与 $c_{v+n}$ 合并，将 $c_{u+n}$ 与 $c_v$ 合并。

当边 $u,v$ 的权值为偶数时，为了不让奇偶性改变，将 $c_u$ 与 $c_v$ 合并，将 $c_{u+n}$ 与 $c_{v+n}$ 合并。

所以我们可以写出一份短小不压行的代码。

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
int fa[200010];
int find(int x){
	if(fa[x]==x)return x;
	return fa[x]=find(fa[x]); 
}
void merge(int x,int y){
	fa[find(x)]=find(y);
}
main(){
	int n,m;
	cin>>n>>m;
	for(int i=1;i<=n*2;i++)fa[i]=i;
	int w,x,y,z;
	while(m--){
		cin>>w>>x>>y>>z;
		if(w==1){
			if(z%2==0){
				merge(x,y);
				merge(x+n,y+n);
			}
			else{
				merge(x,y+n);
				merge(x+n,y);
			}
		}
		else{
			if(find(x)==find(y))cout<<"YES"<<endl;
			else cout<<"NO"<<endl;
		}
	}
	return 0;
}
```

---

### 题解 3：题解：AT_arc036_d [ARC036D] 偶数メートル

- 作者：qnqfff（UID 304534）
- 发布时间：2024-10-12 08:32
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/8kr9zqr2

### 思路

考虑并查集，具体来说，将一个点拆成奇点和偶点，设每次连边为 $(u,v,w)$，分讨。

1. $w$ 为偶数，因为奇偶性不会改变，因此将 $u$ 的奇点和 $v$ 的奇点合并，将 $u$ 的偶点和 $v$ 的偶点合并。

2. $w$ 为奇数，因为奇偶性改变，因此将 $u$ 的奇点和 $v$ 的偶点合并，将 $u$ 的偶点和 $v$ 的奇点合并。

询问直接判断 $u$ 和 $v$ 的偶点是否联通即可。

### 代码

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
#define getchar() (p1==p2&&(p2=(p1=buf)+fread(buf,1,1<<21,stdin),p1==p2)?EOF:*p1++)
char buf[1<<23],*p1=buf,*p2=buf;
int read(){int p=0,flg=1;char c=getchar();while(c<'0'||c>'9'){if(c=='-') flg=-1;c=getchar();}while(c>='0'&&c<='9'){p=p*10+c-'0';c=getchar();}return p*flg;}
int n,m,fa[200010];
int find(int x){return fa[x]==x?x:fa[x]=find(fa[x]);}
void merge(int x,int y){fa[find(x)]=find(y);}
signed main(){
	n=read();m=read();iota(fa+1,fa+1+(n<<1),1);
	while(m--){
		int opt=read(),u=read(),v=read(),w=read();
		if(!(opt^1)){
			if(w&1^1){merge(u,v);merge(u+n,v+n);}
			else{merge(u,v+n);merge(u+n,v);}
		}else cout<<(find(u)^find(v)?"NO\n":"YES\n");
	}
	return 0;
}
```

---

### 题解 4：题解：AT_arc036_d [ARC036D] 偶数メートル

- 作者：CSPAK_Zhangxiuqi0011（UID 678447）
- 发布时间：2025-08-28 03:51
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/vv1aijmx

## 前言
非常好的一道并查集练手题，个人认为难度黄左右。
## 题意简述
给定 $n$ 个点和 $q$ 个操作。操作分两种：在 $x,y$ 之间连一条边权为 $z$ 的边，和查询是否存在从 $x$ 到 $y$ 的总长度为偶数的路径。  
## 思路
其实这是一道比较套路的题。  
首先，看到要求询问**长度为偶数**的路径，稍微观察可以发现这其实还是一个连通性问题，而且需要奇数偶数分情况讨论。  
这时就是一种很套路的做法：把并查集开 $2$ 倍，$1 \sim n$ 代表着路径总长度为偶数的连通情况，$n+1 \sim 2n$ 是路径总长度为奇数的情况。  
那么，加边就很容易了：如果边权为偶数，那么就把 $x,y$ 以及 $x+n,y+n$ 之间连一条边，因为一个数加上一个偶数，奇偶性不变；反之，就把 $x+n,y$ 和 $y+n,x$ 之间连一条边，因为一个数加上一个奇数，奇偶性改变。  
我们用样例 $3$ 举个例子：  
第一步，在 $1,2$ 之间连了边权为 $1$ 的边。这时边权为奇数，所以实际上在并查集中连接的是 $4,2$ 和 $5,1$。  
![](https://cdn.luogu.com.cn/upload/image_hosting/vp43k58c.png)  
第二步，在 $1,3$ 之间连了边权为 $3$ 的边。这时边权为奇数，所以实际上在并查集中连接的是 $4,3$ 和 $6,1$。  
值得注意的是，这时候 $2,3$ 和 $5,6$ 其实已经存在长度为偶数的路径了，在图中也是连通的。后面的 $1,3$ 和 $4,6$ 也是同理，不重复讲了。  
![](https://cdn.luogu.com.cn/upload/image_hosting/v4uly1bg.png)  
第三步，在 $2,3$ 之间连了边权为 $2$ 的边。这时边权为偶数，所以实际上在并查集中连接的是 $2,3$ 和 $5,6$。但是这两对点本来就连通，所以不会在并查集中连边。 
![](https://cdn.luogu.com.cn/upload/image_hosting/a2jqvqnp.png)  
第四步，在 $2,1$ 之间连了边权为 $2$ 的边。这时边权为偶数，所以实际上在并查集中连接的是 $1,2$ 和 $4,5$。  
![](https://cdn.luogu.com.cn/upload/image_hosting/kk2t68z3.png)  
接下来是两个查询操作。可以发现，$1,3$ 和 $2,3$ 都是连通的，所以输出两个 `YES`。
## Code
注意：学习是给自己学的，请不要抄袭他人代码。  
**注意：每个集合的队长最好不要在 $n+1 \sim 2n$ 之间。这道题不会出错，但是有的题会出错！**  
[AC 记录](https://atcoder.jp/contests/arc036/submissions/68851371)  
```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
int fa[200005];
int find(int now){
	return fa[now] == now?now:fa[now] = find(fa[now]);
} 
void merge(int u,int v){
	int fu,fv;
	fu = find(u);
	fv = find(v);
	fa[fu] = fv;
}
signed main() {
//	freopen("1.in","r",stdin);
//	freopen("1.out","w",stdout);
	ios::sync_with_stdio(0);
	cin.tie(0);
	cout.tie(0);
	int n,q;
	cin>>n>>q;
	for(int i = 1;i<=2*n;i++){
		fa[i] = i;
	}
	while(q--){
		int op,x,y,z;
		cin>>op>>x>>y>>z;
		if(op == 1){
			if(z&1){
				merge(y+n,x);
				merge(x+n,y);
			}else{
				merge(x,y);
				merge(x+n,y+n);
			}
		}else{
			cout<<(find(x) == find(y)?"YES\n":"NO\n");
		}
	}
	return 0;
}

```

---

