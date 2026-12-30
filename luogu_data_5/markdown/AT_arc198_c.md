# AT_arc198_c [ARC198C] Error Swap

- 难度：提高+/省选−（difficulty=5）
- 标签：构造
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc198_c

## 题目描述

[problemUrl]: https://atcoder.jp/contests/arc198/tasks/arc198_c

给定长度为 $ N $ 的两个整数序列 $ A=(A_1,A_2,\dots,A_N) $ 和 $ B=(B_1,B_2,\dots,B_N) $。

你可以执行以下操作最多 $ 31000 $ 次：

- 选择满足 $ 1 \le i < j \le N $ 的整数对 $ (i,j) $，并将 $ A_i $ 替换为 $ A_j - 1 $，$ A_j $ 替换为 $ A_i + 1 $。

你的目标是使 $ A = B $。判断目标是否可以实现，如果可以实现，请输出一个满足条件的操作序列。

## 输入格式

输入通过标准输入给出，格式如下：

> $ N $  
> $ A_1\ A_2\ \dots\ A_N $  
> $ B_1\ B_2\ \dots\ B_N $

## 输出格式

如果可以使 $ A = B $，则输出 `Yes`，否则输出 `No`。

此外，如果输出 `Yes`，还需按照以下格式输出操作序列：

> $ M $  
> $ i_1\ j_1 $  
> $ i_2\ j_2 $  
> $ \vdots $  
> $ i_M\ j_M $

其中，$ M $ 表示操作序列的长度，需满足 $ 0 \le M \le 31000 $。$ i_k, j_k $ 表示第 $ k $ 次操作选择的 $ i, j $，需满足 $ 1 \le i_k < j_k \le N $。

如果存在多个解，输出任意一个均可。

## 样例

### 样例输入 #1

```text
4
2 2 1 4
3 2 2 2
```

### 样例输出 #1

```text
Yes
2
1 4
3 4
```

### 样例输入 #2

```text
6
5 4 4 3 4 2
5 1 2 3 4 1
```

### 样例输出 #2

```text
No
```

### 样例输入 #3

```text
7
2 4 2 4 3 2 5
5 4 3 2 5 1 2
```

### 样例输出 #3

```text
Yes
18
5 7
1 7
2 4
1 5
1 5
1 4
4 5
4 5
3 4
5 7
1 5
1 7
1 6
6 7
1 7
2 4
2 5
4 5
```

## 提示

### 约束条件

- $ 2 \le N \le 100 $
- $ 1 \le A_i, B_i \le 100 $

### 样例解释 #1

通过以下操作可以使 $ A = B $：  
- 选择 $ (i,j) = (1,4) $，此时 $ A = (3,2,1,3) $。  
- 选择 $ (i,j) = (3,4) $，此时 $ A = (3,2,2,2) $。  

由于不需要最小化操作次数，以下输出也是正确的：  

```
Yes
6
1 4
3 4
1 2
1 2
1 2
1 2
```

翻译由 DeepSeek V3 完成

## 题解（共 8 篇，已抓取 8 篇）

### 题解 1：Solution：AT_arc198_c [ARC198C] Error Swap

- 作者：Argon_Cube（UID 372983）
- 发布时间：2025-05-27 16:40
- 点赞：13
- 原文链接：https://www.luogu.com.cn/article/k2vvkiaj

以下令值域为 $v$。

----

题目的操作有一种更直观的理解方式，交换时一个数往前跑会 $a\gets a+1$，往后跑会 $a\gets a-1$。注意到操作不会改变整个数组的和，所以 $\sum a_i\neq \sum b_i$ 时无解。

先抛开操作数限制，我们考虑令 $i$ 从小到大，依次让 $a_i\gets b_i$。这个很简单，我们让 $a_i$ 往前跑两步再往后跑回来（即操作 $(i,i+1),(i+1,i+2),(i,i+2)$），就能 $a_i\gets a_i+1$。同理可以让 $a_i\gets a_i-1$，这样就能把 $a_i$ 调整为 $b_i$ 而不影响前面的数。

这个方法会对最后两个数失效。容易手玩出 $a_{n-1}\gets a_{n-1}+1$ 的方案：

$$\begin{aligned}(a_{n-2},a_{n-1},a_n)&\xrightarrow{(n-1,n)}(a_{n-2},a_n-1,a_{n-1}+1)\\&\xrightarrow{(n-2,n-1)}(a_n-2,a_{n-2}+1,a_{n-1}+1)\\&\xrightarrow{(n-2,n)}(a_{n-1},a_{n-2}+1,a_n-1)\\&\xrightarrow{(n-2,n-1)}(a_{n-2},a_{n-1}+1,a_n-1)\end{aligned}$$

现在没有次数限制我们就做完了。但是刚刚那个东西是 $\mathrm O(n^2v)$ 的所以要 $4\times 10^5$ 次操作过不了。

发挥人类智慧，仿效高斯消元，每次先找到一个 $j$ 使得 $|a_j-b_i|$ 最小，然后把 $a_j$ 换到 $a_i$ 上再按上面的做。这样就过了，官方数据下使用操作不超过 $1.5\times 10^4$ 次。

[Code.](https://atcoder.jp/contests/arc198/submissions/66162944)

----

当然我们希望知道这么做为什么能过。定义 $c_i=|a_i-b_i|$。容易发现，当我们处理 $a$ 的前一半时选择的 $j$ 必然满足 $c_j\leq v$，否则显然是不优的，这样每个位置至多操作 $\mathrm O(v)$ 次。剩下的部分变成了一个 $v'=2v,n'=\frac n2$ 的子问题，所以总操作次数是 $\mathrm O(nv\log n)$ 的。这个东西看起来就很跑不满所以过了。

但是我仍然保留这个做法被 Hack 的可能性。令 $F(m,a)$ 表示 $m$ 个 $a$，已经知道令 $a=[F(50,1),F(50,100)],b=[F(50,50),F(50,51)]$ 可以卡到使用 $14673$ 次操作。欢迎 Hack 或者通过精细分析证明这个最坏情况下也是对的。

---

### 题解 2：题解：AT_arc198_c [ARC198C] Error Swap

- 作者：ax_by_c（UID 622711）
- 发布时间：2025-05-28 15:25
- 点赞：6
- 原文链接：https://www.luogu.com.cn/article/agx07d1a

首先特判 $n=2$ 这个 corner case。

序列和显然不变，所以 $\sum a\neq\sum b$ 就无解。

这种题肯定先找基础操作，可以发现：

- $(x,x+1),(x+1,y),(x,x+1),(x,y)$ 可以使 $a_x\leftarrow a_x+1,a_y\leftarrow a_y-1$。

- $(x,y),(x,x+1),(x+1,y),(x,x+1)$ 可以使 $a_x\leftarrow a_x-1,a_y\leftarrow a_y+1$。

于是可以用 $4$ 次操作使两个不相邻的元素转移 $1$ 的量。

考虑从前往后扫，若当前位置需要增加就去后面找一个要减少的位置，反之同理，此处需要 $2nV$ 次操作。

如果全部能找到就只需考虑 $n-2,n-1,n$ 了，但是可能找不到。设当前位置为 $i$，则 $i+2\sim n$ 所需的变化和 $i$ 是同类的，只有 $i+1$ 不是。将 $i+3\sim n$ 与 $i+1$ 操作后就只需考虑 $i,i+1,i+2$ 了。

那么只需要考虑三个数的情况，容易调整第 $1$ 和 $3$ 个数使得 $(1,2)$ 后第 $2$ 个数复原，再次调整第 $1$ 和 $3$ 个数即可。此处需要 $8V+1$ 次操作。

总操作数 $2nV+8V+1$ 可以通过，以下实现是 $O(n^2V)$ 的。

```cpp
#include<bits/stdc++.h>
#define rep(i,l,r) for(int i=(l);i<=(r);i++)
#define per(i,r,l) for(int i=(r);i>=(l);i--)
#define repll(i,l,r) for(ll i=(l);i<=(r);i++)
#define perll(i,r,l) for(ll i=(r);i>=(l);i--)
#define pb push_back
#define ins insert
#define clr clear
using namespace std;
namespace ax_by_c{
typedef long long ll;
typedef pair<int,int> pii;
const int N=105;
int n,a[N],b[N];
vector<pii>ans;
void ad1(int x,int y){
	ans.pb({x,x+1});
	ans.pb({x+1,y});
	ans.pb({x,x+1});
	ans.pb({x,y});
}
void rm1(int x,int y){
	ans.pb({x,y});
	ans.pb({x,x+1});
	ans.pb({x+1,y});
	ans.pb({x,x+1});
}
void FF(int pos){
	int dlt=b[pos]+b[pos+2]-a[pos]-a[pos+2];
	int to=a[pos+1]-1-dlt;
	while(a[pos]<to){
		ad1(pos,pos+2);
		a[pos]++,a[pos+2]--;
	}
	while(a[pos]>to){
		rm1(pos,pos+2);
		a[pos]--,a[pos+2]++;
	}
	ans.pb({pos,pos+1});
	int L=a[pos],R=a[pos+1];
	a[pos]=R-1,a[pos+1]=L+1;
	while(a[pos]<b[pos]){
		ad1(pos,pos+2);
		a[pos]++,a[pos+2]--;
	}
	while(a[pos]>b[pos]){
		rm1(pos,pos+2);
		a[pos]--,a[pos+2]++;
	}
}
void slv(){
	scanf("%d",&n);
	rep(i,1,n)scanf("%d",&a[i]);
	rep(i,1,n)scanf("%d",&b[i]);
	if(n==2){
		if(a[1]==b[1]&&a[2]==b[2]){
			puts("Yes");
			puts("0");
			return ;
		}
		if(a[2]-1==b[1]&&a[1]+1==b[2]){
			puts("Yes");
			puts("1");
			puts("1 2");
			return ;
		}
		puts("No");
		return ;
	}
	int sa=0,sb=0;
	rep(i,1,n)sa+=a[i],sb+=b[i];
	if(sa!=sb){
		puts("No");
		return ;
	}
	puts("Yes");
	rep(i,1,n-2){
		while(a[i]<b[i]){
			int p=0;
			rep(j,i+2,n)if(a[j]>b[j])p=j;
			if(p){
				ad1(i,p);
				a[i]++,a[p]--;
			}
			else{
				per(x,n,i+3){
					while(a[x]<b[x]){
						rm1(i+1,x);
						a[i+1]--,a[x]++;
					}
				}
				FF(i);
				printf("%d\n",(int)ans.size());
				for(auto it:ans)printf("%d %d\n",it.first,it.second);
				return ;
			}
		}
		while(a[i]>b[i]){
			int p=0;
			rep(j,i+2,n)if(a[j]<b[j])p=j;
			if(p){
				rm1(i,p);
				a[i]--,a[p]++;
			}
			else{
				per(x,n,i+3){
					while(a[x]>b[x]){
						ad1(i+1,x);
						a[i+1]++,a[x]--;
					}
				}
				FF(i);
				printf("%d\n",(int)ans.size());
				for(auto it:ans)printf("%d %d\n",it.first,it.second);
				return ;
			}
		}
	}
	FF(n-2);
	printf("%d\n",(int)ans.size());
	for(auto it:ans)printf("%d %d\n",it.first,it.second);
}
void main(){
	int T=1;
//	int csid=0;scanf("%d",&csid);
//  scanf("%d",&T);
    while(T--)slv();
}
}
int main(){
	string __name="";
	if(__name!=""){
		freopen((__name+".in").c_str(),"r",stdin);
		freopen((__name+".out").c_str(),"w",stdout);
	}
	ax_by_c::main();
	return 0;
}
```

---

### 题解 3：题解：AT_arc198_c [ARC198C] Error Swap

- 作者：WaterM（UID 943083）
- 发布时间：2026-01-15 11:29
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/vw3kl5rw

比 D 困难。卡次数。

先判掉一些 corner。比如 $n=2$，和和不相等的情况。  
考虑任意交换 $(i,j)$ 可以干什么。我们能否通过一些操作，实现精细调整？

考虑一个三元组 $(x,y,z)$。我们可以进行以下操作：
$$
(x, y, z) \to (y-1, x+1, z) \to (y-1, z-1, x+2) \to (x+1, z-1, y) \to (x+1, y-1, z)
$$
恰好使得 $x$ 增多了 $1$。同理我们可以构造一个操作使得 $(x,y,z)\to (x-1,y,z+1)$。  
也就是说，我们在 $i\le n-2$ 时可以一一还原 $a_i$。

对于 $i=n-1$ 时的还原，考虑 $(x,y,z)\to (x,y+1, z-1)$。这个操作可以还原 $a_{n-1}$ 偏小的情况。偏大时，可以用前两个操作还原。  
还原了 $a_{1\sim n-1}$，$a_n$ 也就还原了。

然后操作次数爆掉了。  
还原 $i$ 的时候，随机两个后面的下标做工具人。仍然过不去。

还原 $i$ 的时候，如果用了第一种操作，选择 $y$ 更大的；如果用了第二种，选择 $z$ 更小的。  
就可以通过了。时间复杂度不明，操作次数不明。

证明正确性的 q 一下。/xin

---

### 题解 4：题解：[ARC198C] Error Swap

- 作者：A2ure_Sky（UID 665592）
- 发布时间：2025-09-12 21:59
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/2yi1ngco

### [题目传送门](https://www.luogu.com.cn/problem/AT_arc198_c)

> 构造

## 题意

给定长度为 $ N $ 的两个整数序列 $ A=(A_1,A_2,\dots,A_N) $ 和 $ B=(B_1,B_2,\dots,B_N) $。

你可以执行以下操作最多 $ 31000 $ 次：

- 选择满足 $1 \le i < j \le N$ 的整数对 $(i,j)$，并将 $A_i$ 替换为 $A_j - 1$，$A_j$ 替换为 $A_i + 1$。

你的目标是使 $A = B$。判断目标是否可以实现，如果可以实现，请输出一个满足条件的操作序列。

## 题解

这种题都是都需要套路地**将题目给出的操作组合成一种容易维护的操作**。

设题目给定的操作为 $opt(i,j): (A_i,A_j) \rightarrow (A_j-1,A_i+1)$。

发现只对 $2$ 个元素操作只能得出有且仅有的另一种状态，所以我们考虑一种对三元组的操作，经过手玩可以总结出下面几个操作：

- $(A_i,A_j) \rightarrow (A_i-1,A_j+1)$
	- $j \neq n$：$opt(j,j+1) \rightarrow opt(i,j+1) \rightarrow opt(j,j+1) \rightarrow opt(i,j)$，命名为操作 $\alpha(i,j)$。 
	- $i \neq 1$：$opt(i-1,i) \rightarrow opt(i-1,j) \rightarrow opt(i-1,i) \rightarrow opt(i,j)$，命名为操作 $\beta(i,j)$。
	- $i=1,j=n$：$\alpha(i,j-1)\rightarrow\beta(j-1,j)$，命名为操作 $\gamma(i,j)$。
- $(A_i,A_j) \rightarrow (A_i+1,A_j-1)$：就是上一种操作的逆向操作。

我们有了上面两种操作，就可以随便做这道题目了。

令 $C_i=A_i-B_i$，则我们枚举每一个 $C_i$，并枚举 $C_j(i<j)$ 去跟 $C_i$ 匹配，能消就消掉。

下面证明总操作次数是小于 $31000$ 的，对于操作 $\gamma$ 最多只会进行 $N$ 次，不考虑，对于操作 $\alpha,\beta$，单次操作需要消耗 $4$ 个次数，最多进行 $O(\frac N 2 \times \frac N 2)$ 次，最大次数约等于 $10000$ 次，可以通过。

## 代码

```cpp
#include <bits/stdc++.h>
using namespace std;

const int N=105;
const int LIMIT=31000; 
int n,m;
int aa[N],a[N],b[N],c[LIMIT<<1],d[LIMIT<<1];

// (i, j) -> (j - 1, i + 1)
inline void opt(int i,int j){
    // cout<<i<<" "<<j<<"\n";
    c[++m]=i,d[m]=j;
    swap(a[i],a[j]);
    a[i]--,a[j]++;
}

// (i, j) -> (i - 1, j + 1)
// j != n, cost : 4
inline void change1(int i,int j){
    opt(j,j+1);
    opt(i,j+1);
    opt(j,j+1);
    opt(i,j);
}
// i != 1, cost : 4
inline void change2(int i,int j){
    opt(i-1,i);
    opt(i-1,j);
    opt(i-1,i);
    opt(i,j);
}

// i = 1, j = n, cost : 8
inline void change3(int i,int j){
    change1(i,j-1);
    change2(j-1,j);
}

// (i, j) -> (i + 1, j - 1)
// j != n, cost : 4
inline void change4(int i,int j){
    opt(i,j);
    opt(j,j+1);
    opt(i,j+1);
    opt(j,j+1);
}

// i != 1, cost : 4
inline void change5(int i,int j){
    opt(i,j);
    opt(i-1,i);
    opt(i-1,j);
    opt(i-1,i);
}

// i = 1, j = n, cost : 8
inline void change6(int i,int j){
    change5(j-1,j);
    change4(i,j-1);
}

inline void in1(int i,int j){
    if(j!=n) change1(i,j);
    else if(i!=1) change2(i,j);
    else change3(i,j);
}

inline void in2(int i,int j){
    if(j!=n) change4(i,j);
    else if(i!=1) change5(i,j);
    else change6(i,j);
}

inline void output(){
	assert(m<=LIMIT);
    cout<<"Yes\n";
    cout<<m<<"\n";
    for(int i=1;i<=m;i++) cout<<c[i]<<" "<<d[i]<<"\n";
}

int main(){
    cin.tie(nullptr)->sync_with_stdio(false);
    cin>>n;
    for(int i=1;i<=n;i++) cin>>aa[i];
    int sum=0;
    for(int i=1;i<=n;i++) cin>>b[i],a[i]=aa[i]-b[i],sum+=a[i];

    if(sum){
        cout<<"No\n";
        return 0;
    }
    
    if(n==2){
        if(a[1]==0&&a[2]==0) output();
        else if(aa[1]+1==b[2]&&aa[2]-1==b[1]){
            //这里的特判要注意不能用下面的change操作的标准，因为只有两个数不合法。
            opt(1,2);
            output();
        }else cout<<"No\n";
        return 0;
	}

    for(int i=1;i<=n;i++){
        if(!a[i]) continue;
        if(a[i]>0){
            for(int j=i+1;j<=n;j++) while(a[i]>0&&a[j]<0) in1(i,j);
        }
        else{
            for(int j=i+1;j<=n;j++) while(a[i]<0&&a[j]>0) in2(i,j);
        } 
    }
    
    output();
    return 0;  
}
```

---

### 题解 5：题解：AT_arc198_c [ARC198C] Error Swap

- 作者：yzljy（UID 1223312）
- 发布时间：2025-05-27 15:39
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/f7cjhepe

[题目传送门](https://atcoder.jp/contests/arc198/tasks/arc198_c)  
[到我的博客获得更佳阅读体验](https://yzljyawa.github.io/OI/ARC198C-%E9%A2%98%E8%A7%A3/)

## 题意简述

有两个长度为 $n$ 的序列 $A$ 和 $B$。  
定义换交操作为：  

 + 选择 $(i,j)$ 满足 $1\le i<j\le n$，将 $A_{i}$ 替换为 $A_{j}-1$，将 $A_{j}$ 替换为 $A_{i}+1$。  

问能否在 $31000$ 次换交操作内将 $A$ 变成 $B$，若可行，并输出任意一种方案。

## 思路

首先，我们观察到 $A_{i}+A_{j}=(A_{j}-1)+(A_{i}+1)$。因此进行换交操作后，$A$ 数组的和是不会发生改变的。  
那么如果在最开始，$A$ 数组的和**不等于** $B$ 数组的和，那么一定无解。  

另外，我们发现，对于一个数 $A_{i}$，其往前交换几次，数字就会减少多少，而往后交换几次，数字就会增大多少。

对于这种将某种状态，变成另一种状态的构造题，常见的做法是定义一种中间状态 $M$，先将 $A$ 变成 $M$，再将 $M$ 变成 $B$。对于前者直接构造，对于后者，可以倒过来从 $B$ 变成 $M$，再逆序输出操作即可。  
那么这道题可以这么做吗？  
答案是可行的，虽然题目要求中钦定了 $i<j$，但是我们来模拟一下。对于 $a,b$ 这两个数，我们进行两次换交操作，依次可以得到 $b-1,a+1$ 和 $a,b$。因此换交操作是可逆的，只要你保证每次操作的时候，$i<j$ 即可。

对于中间状态，可以设置为例如 $1,1,\dots,1,-(n-1)+\sum_{i=1}^{n}A_{i}$ 之类的。  
但我的方法并不是这么做的，这里介绍一种不需要中间状态的做法。

### 正确的交换操作

首先，我们考虑一种简单得多的情况：将 $A$ 和 $B$ 从小到大排序后，$A=B$。
那么我们只需要枚举 $B_{i}$，去找到到匹配的 $A_{j}$，将 $A_{j}$ 与 $A_{i}$ 进行**交换**即可。这样的话，我们最多进行 $n$ 次**交换**即可。  
我们怎么使用换交操作，做到交换呢？  

假设我们要将 $A_{i}$ 和 $A_{j}$ 两个数进行交换。假如只有这两个数，那么可以达到的状态只有 $A_{j}-1,A_{i}+1$ 和 $A_{i},A_{j}$ 两种，一般情况下，显然是没法完成交换的。因此我们引入一个临时的数 $A_{k}$。

因为钦定了换交操作时 $i<j$，所以我们分三种情况。

1. $k<i<j$：我们相当于要让 $A_{i}$ 往前一次，再往后一次，最后到达 $A_{j}$ 的位置。  
那么我们只需要先将 $A_{k}$ 和 $A_{i}$ 换交，得到 $A_{i}-1,A_{k}+1,A_{j}$。  
然后将 $A_{i}-1$ 和 $A_{j}$ 换交，得到 $A_{j}-1,A_{k}+1,A_{i}$。  
最后将 $A_{j}-1$ 和 $A_{k}+1$ 换交，即可得到 $A_{k},A_{j},A_{i}$。  
2. $i<j<k$：类似上一种情况的分析，可行的步骤如下：  
将 $A_{i}$ 和 $A_{k}$ 换交，得到 $A_{k}-1,A_{j},A_{i}+1$。  
再将 $A_{j}$ 和 $A_{i}+1$ 换交，得到 $A_{k}-1,A_{i},A_{j}+1$。  
最后将 $A_{k}-1$ 和 $A_{j}+1$ 换交，即可得到 $A_{j},A_{i},A_{k}$。  
1. $i<k<j$：这种情况很少会出现，当且仅当 $i=1$ 且 $j=n$ 是会出现。手玩一下可以发现不能像前两种方法一样处理。但是我们可以转化，不妨我们先交换 $A_{k}$ 和 $A_{j}$，再交换 $A_{i}$ 和 $A_{j}$，最后再交换 $A_{i}$ 和 $A_{k}$，这样用 $9$ 步实现了交换 $A_{i}$ 和 $A_{j}$。  
实际上，在思考时，我发现了一种 $5$ 步的方法，具体步骤如下：  
$A_{i}$ 与 $A_{j}$ 换交，得到 $A_{j}-1,A_{k},A_{i}+1$。  
$A_{j}-1$ 与 $A_{k}$ 换交，得到 $A_{k}-1,A_{j},A_{i}+1$。  
$A_{j}$ 与 $A_{i}+1$ 换交，得到 $A_{k}-1,A_{i},A_{j}+1$。  
$A_{k}-1$ 与 $A_{i}$ 换交，得到 $A_{i}-1,A_{k},A_{j}+1$。  
$A_{i}-1$ 与 $A_{j}+1$ 换交，得到 $A_{j},A_{k},A_{i}$。  

根据前文，最多会出现 $1$ 次第三种情况，因此对于开头的问题，最多可能的**换交**操作只会有 $3n+2$ 次。  
换句话说，我们可以在至多 $3n+2$ 次换交操作下，将一个数组重新排列。

### 改变权值

我们不妨先将 $A$ 和 $B$ 从小到大排序，得到 $A'$ 和 $B'$，根据前文，我们只需要将 $A'$ 变成 $B'$，就完成了这道题目。  
此时 $A$ 中的数不一定全部等于 $B$ 中的数，我们需要增加一些数的权值，降低一些数的权值。  

我们现在有两个数 $A_{i}$ 和 $A_{j}$，我们有两种操作：  
操作一：将 $A_{i}$ 变成 $A_{i}-1$，将 $A_{j}$ 变成 $A_{j}+1$。  
实现过程，我们先将 $A_{i}$ 和 $A_{j}$ **交换**，然后再使用一次**换交**操作即可。  
操作二：将 $A_{i}$ 变成 $A_{i}+1$，将 $A_{j}$ 变成 $A_{j}-1$。  
实现过程：我们先将 $A_{i}$ 和 $A_{j}$ **换交**，得到 $A_{j}-1$ 和 $A_{i}+1$，然后再**交换**即可。

这样，我们在不改变原数的顺序的情况下，完成了改变权值的操作。

实际上，我们也可以通过不断将某个数往前挪和往后挪来实现这一个数的加和减，这也是一种正确的方法，可以尝试自行思考一下。

### 正解

根据前文的判断，此时一定有 $\sum_{i=1}^{n}A_{i}=\sum_{i=1}^{n}B_{i}$。并且需要降低的权值的和是等于需要增加的权值的，并且我们现在是两个有序的数组，那么我们不妨使用双指针来实现。  
假如 $A'_{l}>B'_{l}$ 或者 $A'_{r}<B'_{r}$，那么我们用前面的操作一。  
假如 $A'_{l}<B'_{l}$ 或者 $A'_{r}>B'_{r}$，那么我们用前面的操作二。  
假如 $A'_{l}=B'_{l}$，那么我们将 $l$ 往右挪动。  
假如 $A'_{r}=B'_{r}$，那么我们将 $r$ 往左挪动。  
当 $l=r$ 的时候，我们便完成了任务。

我们来计算一下所需的换交次数。  
首先是从 $A$ 变成 $A'$ 以及从 $B'$ 变成 $B$，这个需要至多 $6n+4$ 次操作。  
接下来是从 $A'$ 变成 $B'$。因为和相等，两个数组均有序，双指针使得我们相当于是两边一起处理，所以可能的最大需要调整次数为 $\dfrac{n}{2}V$，所需的换交次数至多为 $4\times\dfrac{n}{2}V+2V=2nV+2V$。  
两者加一起得到 $2nV+2V+6n+4$，因为 $n$ 和 $V$ 同阶，所以也就是 $2n^2+8n+4$，最大也就是当 $n=100$ 时，值为 $20804$，轻松通过。

## 一处细节

发现我们前面的所有操作都基于存在一个临时的位置 $k$，那么当 $n=2$ 时，上述方法都不管用。  
但是因为在同一对 $(i,j)$ 进行两次换交操作会恢复原样，所以 $n=2$ 时只会有 $A_{1},A_{2}$ 和 $A_{2}-1,A_{1}+1$ 两种情况。直接和 $B$ 比较一下即可。

## 代码

```cpp
// Problem: C - Error Swap
// Contest: AtCoder - AtCoder Regular Contest 198 (Div. 2)
// URL: https://atcoder.jp/contests/arc198/tasks/arc198_c
// Memory Limit: 1024 MB
// Time Limit: 2000 ms
// 
// Powered by CP Editor (https://cpeditor.org)

#include<bits/stdc++.h>
using namespace std;
const int MAXN=1e5+10;
const int mod1=1e9+7;
const int mod2=998244353;
const int inf_int=0x7f7f7f7f;
const long long inf_long=0x7f7f7f7f7f7f7f7f;
const double eps=1e-9;
char Buf[1<<23],*P1=Buf,*P2=Buf;
#define getchar() (P1==P2&&(P2=(P1=Buf)+fread(Buf,1,1<<23,stdin),P1==P2)?EOF:*P1++)
template<typename type>
inline void read(type &x){
	x=0;
	bool f=false;
	char ch=getchar();
	while(ch<'0'||ch>'9') f|=ch=='-',ch=getchar();
	while(ch>='0'&&ch<='9') x=x*10+(ch^48),ch=getchar();
	if(f) x=-x;
}
template<typename type,typename... args>
inline void read(type &x,args&... y){
	read(x),read(y...);
}

int n,a[MAXN],b[MAXN],A[MAXN],B[MAXN],suma,sumb;
vector<pair<int,int> > ans;

//z x y
//x-1 z+1 y
//y-1 z+1 x
//z y x

//x z y
//y-1 z x+1
//z-1 y x+1
//z-1 x y+1
//x-1 z y+1
//y z x

//x y z
//z-1 y x+1
//z-1 x y+1
//y x z

void swap(int x,int y,int z){
	if(z<x){
		ans.push_back(make_pair(x,z));
		ans.push_back(make_pair(z,y));
		ans.push_back(make_pair(x,z));
	}
	else if(z<y){
		ans.push_back(make_pair(x,y));
		ans.push_back(make_pair(x,z));
		ans.push_back(make_pair(z,y));
		ans.push_back(make_pair(x,z));
		ans.push_back(make_pair(x,y));
	}
	else{
		ans.push_back(make_pair(x,z));
		ans.push_back(make_pair(y,z));
		ans.push_back(make_pair(x,z));
	}
	swap(a[x],a[y]);
}

signed main(){
	read(n);
	for(int i=1;i<=n;i++) read(a[i]),suma+=a[i],A[i]=a[i];
	for(int i=1;i<=n;i++) read(b[i]),sumb+=b[i],B[i]=b[i];
	if(suma!=sumb){
		cout<<"No\n";
		return 0;
	}
	if(n==2){
		bool state=false;
		if(a[1]==b[1]) state=true;
		if(!state){
			ans.push_back(make_pair(1,2));
			swap(a[1],a[2]);
			a[1]--;a[2]++;
			if(a[1]==b[1]) state=true;
			if(!state){
				cout<<"No\n";
				return 0;
			}
		}
	}
	else{
		sort(A+1,A+n+1);sort(B+1,B+n+1);
		for(int i=1;i<=n;i++){
			for(int j=i;j<=n;j++){
				if(A[i]==a[j]){
					if(i==j) break;
					swap(i,j,i==1?(j==n?2:n):1);
					break;
				}
			}
		}
		for(int l=1,r=n;l<r;){
			while(a[l]==B[l]&&l<=n) l++;
			while(a[r]==B[r]&&r>=1) r--;
			while(a[l]<B[l]||a[r]>B[r]){
				ans.push_back(make_pair(l,r));
				swap(a[l],a[r]);
				a[l]--;a[r]++;
				swap(l,r,l==1?(r==n?2:n):1);
			}
			while(a[l]==B[l]&&l<=n) l++;
			while(a[r]==B[r]&&r>=1) r--;
			while(a[l]>B[l]||a[r]<B[r]){
				swap(l,r,l==1?(r==n?2:n):1);
				ans.push_back(make_pair(l,r));
				swap(a[l],a[r]);
				a[l]--;a[r]++;
			}
		}
		for(int i=1;i<=n;i++){
			for(int j=i;j<=n;j++){
				if(b[i]==a[j]){
					if(i==j) break;
					swap(i,j,i==1?(j==n?2:n):1);
					break;
				}
			}
		}
	}
	cout<<"Yes\n";
	for(int i=0;i<ans.size();i++) if(ans[i].first>ans[i].second) swap(ans[i].first,ans[i].second);
	cout<<ans.size()<<endl;
	for(int i=0;i<ans.size();i++) cout<<ans[i].first<<" "<<ans[i].second<<endl;
	return 0;
}
```

---

### 题解 6：题解：AT_arc198_c [ARC198C] Error Swap

- 作者：shinzAnmono（UID 610557）
- 发布时间：2025-05-27 14:04
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/wxavmfn1

首先，发现操作不改变序列总和，$\sum a_i\neq \sum b_i$ 显然无解。设 $c_i=a_i-b_i$。

考虑对于 $1\leq x<y<z\leq n$ 的三元组 $(a_x,a_y,a_z)$ 以及如下四种操作：

1. $(a_x,a_y,a_z)\rightarrow(a_y-1,a_x+1,a_z)\rightarrow(a_y-1,a_z-1,a_x+2)\rightarrow(a_x+1,a_z-1,a_y)\rightarrow(a_x+1,a_y-1,a_z)$
2. $(a_x,a_y,a_z)\rightarrow(a_x,a_z-1,a_y+1)\rightarrow(a_z-2,a_x+1,a_y+1)\rightarrow(a_y,a_x+1,a_z+1)\rightarrow(a_x,a_y-1,a_z+1)$
3. $(a_x,a_y,a_z)\rightarrow(a_z-1,a_y,a_x+1)\rightarrow(a_z-1,a_x,a_y+1)\rightarrow(a_x-1,a_z,a_y+1)\rightarrow(a_x-1,a_y,a_z+1)$
4. $(a_x,a_y,a_z)\rightarrow(a_z-1,a_y,a_x+1)\rightarrow(a_y-1,a_z,a_x+1)\rightarrow(a_x,a_z,a_y)\rightarrow(a_x,a_y-1,a_z+1)$

由这四种操作，我们可以在 $4$ 次操作内完成将一个 $c_i>0$ 的位置 $-1$ 并且将一个 $c_j<0$ 的位置 $+1$。

注意特判 $n=2$ 和三元组的存在性情况。多出来的额外次数可以用来处理三元组。

```cpp
#include<iostream>
#include<algorithm>
#include<numeric>
#include<vector>
const int sz=110;
int A[sz],B[sz];
std::vector<std::pair<int,int>>ans;
void adda(int a,int b,int c){
  ans.emplace_back(a,b);
  ans.emplace_back(b,c);
  ans.emplace_back(a,c);
  ans.emplace_back(b,c);
  A[a]++,A[b]--;
}
void addb(int a,int b,int c){
  ans.emplace_back(b,c);
  ans.emplace_back(a,b);
  ans.emplace_back(a,c);
  ans.emplace_back(a,b);
  A[b]++,A[c]--;
}
void suba(int a,int b,int c){
  ans.emplace_back(a,c);
  ans.emplace_back(b,c);
  ans.emplace_back(a,b);
  ans.emplace_back(b,c);
  A[a]--,A[c]++;
}
void subb(int a,int b,int c){
  ans.emplace_back(a,c);
  ans.emplace_back(a,b);
  ans.emplace_back(a,c);
  ans.emplace_back(b,c);
  A[b]--,A[c]++;
}
int main(){
  std::ios::sync_with_stdio(false);
  std::cin.tie(nullptr);
  int n;
  std::cin>>n;
  for(int i=1;i<=n;i++)std::cin>>A[i];
  for(int i=1;i<=n;i++)std::cin>>B[i];
  if(std::accumulate(A+1,A+n+1,0)!=std::accumulate(B+1,B+n+1,0))std::cout<<"No\n",exit(0);
  if(n==2){
    if(A[1]==B[1])std::cout<<"Yes\n0\n";
    else if(A[1]==B[2]-1)std::cout<<"Yes\n1\n1 2\n";
    else std::cout<<"No\n";
    return 0;
  }
  for(int i=1,j=2,k=1;i<n;i++){
    while(A[i]>B[i]){
      while(j<n&&A[j]>=B[j])j++;
      if(i==1&&j==2)j++;
      while(j<n&&A[j]>=B[j])j++;
      if(i!=1&&j==i+1)subb(i-1,i,j);
      else suba(i,i+1,j);
    }
    while(A[i]<B[i]){
      while(k<n&&A[k]<=B[k])k++;
      if(i!=1&&k==n)addb(i-1,i,k);
      else if(i==1&&k==n)adda(i,i+1,k);
      else adda(i,k,k+1);
    }
  }
  std::cout<<"Yes\n"<<ans.size()<<"\n";
  for(auto [x,y]:ans)std::cout<<x<<" "<<y<<"\n";
  return 0;
}
```

---

### 题解 7：题解：AT_arc198_c [ARC198C] Error Swap

- 作者：NanakoCodamorTulip（UID 803885）
- 发布时间：2026-09-24 17:04
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/fo337mei

手玩一下发现：\
操作序列：$(i,j), (i,k), (i,j), (j,k)$，可以 $A_j - 1, A_k + 1$。\
操作序列：$(j,k), (i,j), (i,k), (i,j)$，可以 $A_j + 1, A_k - 1$。\
操作序列：$(i,j), (j,k), (i,j), (i,k)$，可以 $A_i + 1, A_k - 1$。 \
操作序列：$(i,k), (i,j), (j,k), (i,j)$，可以 $A_i - 1, A_k + 1$。 \
操作序列：$(j,k), (i,k), (j,k), (i,j)$，可以$A_i - 1, A_j + 1$。 \
操作序列：$(i,j), (j,k), (i,k), (j,k)$，可以 $A_i + 1, A_j - 1$。\
遍历序列 $a$ 找到满足下标满足 $i<j，a_i>b_i，a_j<b_j$，执行一次操作组合，可以让两数组差绝对值 $-2$，反之亦然。\
这样最多 $4\times \frac 1 2NV$ 次操作，显然能过。\
时间复杂度 $O(N^2V)$。\
具体细节很多，详见代码。
```cpp
#include<bits/stdc++.h>
#define op(i,j) operate.push_back(make_pair(i,j))
using namespace std;
const int N=105;
int n,a[N],b[N],sa,sb;
int main(){
	cin>>n;
	for(int i=1;i<=n;i++){
		cin>>a[i];
		sa+=a[i];
	}
	for(int i=1;i<=n;i++){
		cin>>b[i];
		sb+=b[i];
	}
	if(sa!=sb){
		cout<<"No";
		return 0;
	}
	if(n==2){
		if(a[1]==b[1]&&a[2]==b[2]){
			cout<<"Yes\n0";
			return 0;
		}
		if(a[2]-1==b[1]&&a[1]+1==b[2]){
			cout<<"Yes\n1\n1 2";
			return 0;
		}
		cout<<"No";
		return 0;
	}
	cout<<"Yes\n";
	vector<pair<int,int>>operate;
	while(a[1]<b[1]){
		for(int i=2;i<=n;i++){
			if(a[i]>b[i]){
				if(i==n){//i=1 j=2 k=n 
					op(1,2),op(2,n),op(1,2),op(1,n);
				}else{//i=1 j=i k=i+1
					op(1,i),op(i,i+1),op(1,i+1),op(i,i+1);
				}
				a[1]++,a[i]--;
				break;
			}
		}
	}
	while(a[1]>b[1]){
		for(int i=2;i<=n;i++){
			if(a[i]<b[i]){
				if(i==n){//i=1 j=2 k=n 
					op(1,n),op(1,2),op(2,n),op(1,2);
				}else{//i=1 j=i k=i+1
					op(i,i+1),op(1,i+1),op(i,i+1),op(1,i);
				}
				a[1]--,a[i]++;
				break;
			}
		}
	}
	bool ok=false;
	while(!ok){
		ok=true;
		for(int i=1;i<=n;i++){
			if(a[i]<b[i]){
				for(int j=i+1;j<=n;j++){
					if(a[j]>b[j]){//i=1 j=i k=j
						op(i,j),op(1,i),op(1,j),op(1,i);
						a[i]++,a[j]--,ok=false;
						break;
					}
				}
			}
			if(a[i]>b[i]){
				for(int j=i+1;j<=n;j++){
					if(a[j]<b[j]){//i=1 j=i k=j
						op(1,i),op(1,j),op(1,i),op(i,j);
						a[i]--,a[j]++,ok=false;
						break;
					}
				}
			}
		}
	}
	cout<<operate.size()<<'\n';
	for(auto x:operate){
		cout<<x.first<<' '<<x.second<<'\n';
	}
}
```

---

### 题解 8：[ARC198C] 题解

- 作者：Hoks（UID 551100）
- 发布时间：2025-06-02 15:34
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/7dtjvwla

## 前言
简单题，猫猫怎么调了一个世纪。
## 思路分析
首先操作肯定不改变总和，所以如果 $a,b$ 的总和不相同显然无解先判掉。

然后比较朴素的想法嘛，对每个 $i$ 考虑把 $a_i$ 变成 $b_i$。

那么我们就是考虑在 $[i+1,n]$ 这一块构造一个 $b_i+1$ 出来，再一次操作就可以转过来了。

那么直接从 $a_{i+1}$ 开始操作，和前面一个数操作就是 $-1$，和后面一个数操作就是 $+1$，尝试调整出一个 $b_i+1$。

那现在就有一个问题了，要是操作到 $i+1,n$ 这两端点了后面没数了怎么办。

容易发现的是，通过 $(x,l),(x,r),(x,l)$ 操作（其中的大小区分另说），我们可以实现 $l,r$ 这两个数的交换。

证明就是手模一下即可。

那么这样的话我们走到两端点后交换到另一个端点即可。

最后算一下次数，每增加 $1$ 最多需要 $4$ 步，但是段长是从 $n-1,n-2,n-3$ 一直减小到 $2$ 而不是一直为 $2$ 的，所以显然卡不满，卡满大概也就 $20000$ 次左右？

没仔细算但肯定是能过的（交换操作不多嘛）。

个人实现略有欠缺还要把最后两个数单拎出来做。

还有注意下 $n=2$ 的情况。
## 代码

```cpp
#include<bits/stdc++.h>
#define int long long
#define mid ((l+r)>>1)
#define ls (p<<1)
#define rs (ls|1)
using namespace std;
const int N=1e6+10,M=18,V=1e6,INF=1e9,mod=998244353;
int n,m,a[N],b[N];char s[N],t[N];vector<pair<int,int>>ans;
namespace Fast_IO
{
	static char buf[1000000],*paa=buf,*pd=buf,out[10000000];int length=0;
	#define getchar() paa==pd&&(pd=(paa=buf)+fread(buf,1,1000000,stdin),paa==pd)?EOF:*paa++
	inline int read()
	{
		int x(0),t(1);char fc(getchar());
		while(!isdigit(fc)){if(fc=='-') t=-1;fc=getchar();}
		while(isdigit(fc)) x=(x<<1)+(x<<3)+(fc^48),fc=getchar();
		return x*t;
	}
	inline void flush(){fwrite(out,1,length,stdout);length=0;}
	inline void put(char c){if(length==9999999) flush();out[length++]=c;}
	inline void put(string s){for(char c:s) put(c);}
	inline void print(int x)
	{
		if(x<0) put('-'),x=-x;
		if(x>9) print(x/10);
		put(x%10+'0');
	}
	inline bool chk(char c) { return !(c=='?'||c=='$'||c=='@'||c=='.'||c>='a'&&c<='z'||c>='A'&&c<='Z'||c>='0'&&c<='9'); }
	inline bool ck(char c) { return c!='\n'&&c!='\r'&&c!=-1; }
	inline void rd(char s[],int&n)
	{
		s[++n]=getchar();
		while(chk(s[n])) s[n]=getchar();
		while(ck(s[n])) s[++n]=getchar();
		n--;
	}
}
using namespace Fast_IO;
inline void get(int l,int r)
{
	if(l>r) swap(l,r);
	ans.emplace_back(l,r);
	int x=a[l];a[l]=a[r]-1;a[r]=x+1;
}
inline void swp(int l,int r)
{
	if(l>r) swap(l,r);
	int x=1;if(l==x) x++;if(x==r) x++;
	get(x,l),get(x,r),get(x,l);
}
inline void solve()
{
	n=read();int s1=0,s2=0;
	for(int i=1;i<=n;i++) s1+=(a[i]=read());
	for(int i=1;i<=n;i++) s2+=(b[i]=read());
	if(s1!=s2) return put("No\n");
	if(n==2)
	{
		if(a[n]<b[n]) return put("No\n");
		while(a[n]>b[n]) get(1,2);goto ot;
	}
	for(int i=1;i<n-1;i++)
	{
		if(a[i]==b[i]) continue;int j=i+1;
		while(a[j]<b[i]+1)
			if(j==n) swp(j,i+1),j=i+1;
			else get(j,j+1),j++;
		while(a[j]>b[i]+1)
			if(j==i+1) swp(j,n),j=n;
			else get(j,j-1),j--;
		get(i,j);
	}while(a[n]<b[n]) swp(n-1,n),get(n-1,n);
	while(a[n]>b[n]) get(n-1,n),swp(n-1,n);
	ot:;put("Yes\n");print(ans.size());put('\n');
	for(auto [l,r]:ans) print(l),put(' '),print(r),put('\n');
}
signed main()
{
	int T=1;
	// T=read();
	while(T--) solve();
	genshin:;flush();return 0;
}
```

---

