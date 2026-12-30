# AT_arc197_d [ARC197D] Ancestor Relation

- 难度：提高+/省选−（difficulty=5）
- 标签：组合数学, bitset
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc197_d

## 题目描述

给你一个 $N\times N$ 的矩阵 $A$，其中每一项只会是 $0$ 或 $1$。

请找出有多少种不同的 $N$ 个点的树 $G$，使得：

$\forall 1\le i,j\le N,A_{i,j}=1$，当且仅当 $i=j$，或以结点 $1$ 为根时，$i$ 是 $j$ 的祖先或 $j$ 是 $i$ 的祖先。

两棵树不同，当且仅当存在两个结点 $i,j$，在其中一棵树上它们之间有直接连边而在另一棵树上没有。

请输出答案对 $998244353$ 取模后的结果。

## 输入格式

多组数据。第一行一个整数 $T$，表示接下来有 $T$ 组数据。

对于每组数据：\
第一行一个整数 $N$。\
接下来 $N$ 行，每行 $N$ 个整数，构成一个由 $0$ 和 $1$ 组成的大小为 $N\times N$ 的矩阵 $A$。

## 输出格式

每组数据输出一行一个整数，表示答案对 $998244353$ 取模的结果。

## 样例

### 样例输入 #1

```text
5
3
1 1 1
1 1 0
1 0 1
3
1 1 1
1 1 1
1 1 1
3
1 0 0
0 1 0
0 0 1
3
1 0 1
0 1 1
1 1 1
7
1 1 1 1 1 1 1
1 1 0 1 0 1 1
1 0 1 1 1 1 0
1 1 1 1 1 1 1
1 0 1 1 1 1 0
1 1 1 1 1 1 1
1 1 0 1 0 1 1
```

### 样例输出 #1

```text
1
2
0
0
8
```

## 提示

**数据范围**

保证 $1\le T\le 10^5,2\le N\le 400,A_{i,j}\in\{0,1\},A_{i,i}=1,A_{i,j}=A_{j,i}$。

保证一个测试点中 $\sum N^2\le 400^2=1.6\times 10^5$。

**样例解释**

对于第一组数据，唯一满足条件的树 $G$ 如下所示：

![](https://img.atcoder.jp/arc197/047f79d01c371fe5f47850c631892671.png)

对于第二组数据，唯二满足条件的树 $G$ 如下所示：

![](https://img.atcoder.jp/arc197/ff998867883faff858791a57f8497f6d.png)

By @[chenxi2009](/user/1020063)

## 题解（共 12 篇，已抓取 12 篇）

### 题解 1：[ARC197D] Ancestor Relation 题解

- 作者：ToBeDetermined（UID 725640）
- 发布时间：2025-05-05 15:14
- 点赞：10
- 原文链接：https://www.luogu.com.cn/article/fceh0yc7

好题啊好题。记 $b_i$ 表示矩阵的第 $i$ 行的内容（用 bitset 维护）。

考虑什么时候有 $a_{u, v} = 1$。因为与孩子有关系的节点一定与祖先有关系，但与祖先有关系的节点不一定与孩子有关系。所以有 $b_u | b_v = b_u$ 或 $b_u | b_v = b_v$，前者对应 $u$ 是 $v$ 的祖先，后者则对应 $v$ 是 $u$ 的祖先。容易证明这是一个充要条件，那么若 $a_{u, v} = 0$，则一定不存在 $b_u | b_v = b_u$ 与 $b_u | b_v = b_v$。

接下来考虑一种特殊情况：$b_u = b_v$，此时 $u, v$ 在一条没有任何分岔的一条“链”上，那么这条链上的节点的位置就可以互换。设一组 $b_i$ 相同的点的数量为 $sz$，那么这一组点可以带来 $sz!$ 的贡献。

此外，$\forall i \in [1, n]$，显然需要有 $a_{i, 1} = 1, a_{1, i} = 1$。那么我们就总结出以下三条条件或贡献：

- $\forall i \in [1, n], a_{i, 1} = 1, a_{1, i} = 1$。
- $b_u | b_v = b_u$ 或 $b_u | b_v = b_v$，当且仅当 $a_{u, v} = 1$。（等价于：$a_{u, v} = 1$，当且仅当 $b_u | b_v = b_u$ 或 $b_u | b_v = b_v$。）
- 对于极多的 $sz$ 个 $b_i$ 相同的数，可以带来 $sz!$ 的贡献。

于是按以上三点计算即可。时间复杂度 $O(\frac{n^3}{w})$。

[提交记录](https://atcoder.jp/contests/arc197/submissions/65525469)。

---

### 题解 2：题解：AT_arc197_d [ARC197D]Ancestor Relation

- 作者：wjyppm1403（UID 578829）
- 发布时间：2025-10-28 19:15
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/44ou2py6

分析样例，我们发现对于一条链上的节点，其位置可以互相重排满足条件，贡献是阶乘级别的。但是遇到了有多个儿子的节点，这条链就会终止，然后从儿子开始新的链，见下图：

![](https://cdn.luogu.com.cn/upload/image_hosting/5qyr35x7.png)

那么我们只需要找出这些极长链就可以，考虑怎么找出，容易发现对于链中的点其祖先关系集合是一样的，对于到矩阵上就是链上两点矩阵行信息一致，问题在于如何快速比较行信息，这是 $O(n^3)$ 的，可以用 bitset 优化到 $O(\dfrac{n^3}{w})$。找出链和链大小 $siz$ 后，这条链的贡献就是 $siz!$，最后把各个链的答案乘起来即可。

现在问题在于判断无解，注意到我们有祖先关系的限制，所以依靠这个关系判断即可，有解条件必定有：

- 所有 $a_{1,i}$ 和 $a_{i,1}$ 全为 1，因为其为树根不可能没有祖先关系。
- 祖先关系有相等和包含的关系，例如 $a_{j}\subseteq a_i$ 但矩阵表明 $a_{i}$ 不是 $a_{j}$ 祖先，或祖先集合不包含（相等）但是为祖先关系也不合法。

容易证明上述两个条件满足，必定存在一种构造方式。判断还是 $O(\dfrac{n^3}{w})$ 的，所以时间复杂度也是 $O(\dfrac{n^3}{w})$。

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
constexpr int MN=520,MOD=998244353;
int pw[MN],n,ans;
bool vis[MN];
bitset<MN> a[MN];

void initpw(){
    pw[0]=1;
    for(int i=1;i<MN;i++){
        pw[i]=pw[i-1]*i%MOD;
    }
}

void init(){
    for(int i=1;i<=n;i++){
        vis[i]=0;
        a[i].reset();
    }
    ans=1;
}

void solve(){
    cin>>n;
    init();
    for(int i=1;i<=n;i++){
        for(int j=1;j<=n;j++){
            int x;
            cin>>x;
            a[i][j]=x;
        }
    }   

    for(int i=1;i<=n;i++){
        if(!a[1][i]||!a[i][1]){
            cout<<0<<'\n';
            return;
        }
    }
    for(int i=2;i<=n;i++){
        for(int j=2;j<=n;j++){
            if(((a[i]|a[j])==a[i])||(a[i]|a[j])==a[j]){
                if(!a[i][j]){
                    cout<<0<<'\n';
                    return;
                }
            }else if(a[i][j]){
                cout<<0<<'\n';
                return;
            }
        }
    }   
    for(int i=2;i<=n;i++){
        if(vis[i]) continue;
        int cnt=1;
        vis[i]=1;
        for(int j=i+1;j<=n;j++){
            if(a[i]==a[j]){
                cnt++;
                vis[j]=1;
            }
        }
        ans=ans*pw[cnt]%MOD;
    }
    cout<<ans<<'\n';
}

signed main(){
    initpw();
    int T;
    cin>>T;
    while(T--){
        solve();
    }   
    return 0;
}
```

---

### 题解 3：题解：AT_arc197_d 祖孙关系

- 作者：Shuhang_JOKER1（UID 1366923）
- 发布时间：2025-08-15 18:22
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/a146m0hk

~~这题考试的时候没开 long long，痛失 30 分 qaq。~~

### 题目描述：

给定一个 $N×N$ 的 01 矩阵 $A$，统计满足特定条件的树的数量。若 $A_{i,j}=1$，那么在树 $G$ 中，顶点 $i$ 是顶点 $j$ 的祖先，或者顶点 $j$ 是顶点 $i$ 的祖先。树 $G$ 中，顶点 $1$ 是树的根。

### 题目分析：

首先，观察题目，我们首先要判断树 $G$ 合不合法。

一共有几种情况呢：

首先，所有 $a_{i,1}$ 和 $a_{1,j}$ 肯定都为 $1$，因为 $1$ 是树的根。否则就是不可能的，就直接输出 $0$。

然后，如果满足任意一个点是 $i$ 的祖先，那么也是 $j$ 的祖先， 或者满足任意一个点是 $j$ 的祖先，那么也是 $i$ 的祖先，那么 $A_{i,j}=1$。如果不是，就直接输出 $0$。当然如果不满足，那么 $A_{i,j}=0$。如果不是，也直接输出 $0$。

### 题目解答：

刚刚已经判断了可不可能，接下来我们计算结果。

我们可以发现，如果 $A_i$ 的所以元素都和 $A_j$ 相等，说明两点的最近公共祖先是两点之一。

那么我们只需要选一个点 $i$ 为起点，如果 $i$ 和 $j$ 的最近公共祖先是 $i$ 或 $j$，那么加入。

这样就能选出一条从上到下的直线。把其中的顶点都标记。那么满足条件的直线的数量就是这条直线中顶点个数的阶乘。下一次从未标记的节点中再继续找。

最后的答案就是这些阶乘乘起来。

实际代码可以用 bitset 存储 $A$ 矩阵。

### 代码：

在算阶乘的时候取模会超 int，记得开 long long！

```cpp
#include <bits/stdc++.h>
#define int long long  // 定义 int 为 long long 类型
using namespace std;
const int mod = 998244353;  // 模数
int t,n,fact[405];  // t 测试用例数，n 矩阵大小，fact存储阶乘
bitset<405>a[405];  // 使用 bitset 存储矩阵，优化空间和时间
bool vis[405];  // 标记数组，用于记录顶点是否已被分组
void init(){// 初始化阶乘数组
    fact[0]=1;
    for(int i=1;i<=400;i++)
        fact[i]=fact[i-1]*i%mod;  // 计算阶乘并取模
}
signed main(){
    ios::sync_with_stdio(0);
    cin.tie(0);
    cout.tie(0);  // 优化输入输出
    init();  // 初始化阶乘数组
    cin>>t;  // 读取测试用例数
    while(t--){
        memset(vis,0,sizeof vis);  // 重置 vis 数组
        for(int i=0;i<405;i++)
            a[i].reset();  // 重置矩阵 a
        cin>>n;  // 读取矩阵大小
        // 读取矩阵
        for(int i=1;i<=n;i++){
            for(int j=1;j<=n;j++){
                int x;
                cin>>x;
                a[i][j]=x;  // 存储矩阵元素
            }
        }
        bool flag=false;
        // 检查顶点 1 是否为所有顶点的祖先（A[i][1] 和 A[1][i] 必须全为 1）
        for(int i=1;i<=n;i++){
            if(!a[i][1] || !a[1][i]){
                flag=true;
                break;
            }
        }
        if(flag){  // 不满足条件直接输出 0
            cout<<0<<endl;
            continue;
        }
        // 检查祖先关系的有效性
        for(int i=2;i<=n;i++){
            for(int j=2;j<=n;j++){
                // 如果 i 的祖先是 j 的祖先的超集或子集
                if((a[i]|a[j])==a[i]||(a[i]|a[j])==a[j]){
                    if(!a[i][j]){  // 但 A[i][j] 不为 1，矛盾
                        flag=true;
                        break;
                    }
                }
                else{  // 如果 i 和 j 的祖先集合互不包含
                    if(a[i][j]){  // 但 A[i][j] 为 1，矛盾
                        flag=true;
                        break;
                    }
                }
            }
            if(flag)
                break;
        }
        if(flag){  // 不满足条件直接输出 0
            cout<<0<<endl;
            continue;
        }
        // 计算满足条件的树的数量
        int mulans=1;
        for(int i=2;i<=n;i++){
            if(vis[i]) continue;  // 如果顶点 i 已被分组，跳过
            int cnt=1;  // 当前组的顶点数
            // 寻找与顶点 i 祖先集合相同的顶点
            for(int j=i+1;j<=n;j++){
                if(a[i]==a[j]){
                    cnt++;
                    vis[j]=1;  // 标记已分组
                }
            }
            mulans=mulans*fact[cnt]%mod;  // 乘以当前组的排列数
        }
        cout<<mulans<<endl;  // 输出结果
    }
    return 0;
}
```

---

### 题解 4：题解：AT_arc197_d 祖孙关系

- 作者：_Love_Cat_（UID 1042986）
- 发布时间：2025-07-26 11:39
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/g4lj19o4

### 题目描述

给你一个 $N\times N$ 的矩阵 $A$，其中每一项只会是 $0$ 或 $1$。

请找出有多少种不同的 $N$ 个点的树 $G$，使得：

$\forall 1\le i,j\le N,A_{i,j}=1$，当且仅当 $i=j$，或以结点 $1$ 为根时，$i$ 是 $j$ 的祖先或 $j$ 是 $i$ 的祖先。

两棵树不同，当且仅当存在两个结点 $i,j$，在其中一棵树上它们之间有直接连边而在另一棵树上没有。

请输出答案对 $998244353$ 取模后的结果。

### 数据范围

保证 $1\le T\le 10^5,2\le N\le 400,A_{i,j}\in\{0,1\},A_{i,i}=1,A_{i,j}=A_{j,i}$。

保证一个测试点中 $\sum N^2\le 400^2=1.6\times 10^5$。


我们可以记 $s_i$ 为第 $i$ 行的 $0,1$ 情况，我们可以使用 $bitset$ 维护，比如 `bitset<int> s[maxn]` ，其中 $maxn$ 是正方形的边长。考虑如果 $a_{i,j}=1$ 时，要么 $i$ 是 $j$ 的祖先，要么 $j$ 是 $i$ 的祖先，我们知道，如果是一条链，那么 $i$ 能到达的点和 $j$ 能到达的点是一样的。而如果链上有分叉，那么 $j$ 能到达的点 $i$ 一定能到达， $i$ 能到达的点 $j$ 不一定能到达，所以， $i$ 点的到达情况一定包含 $j$ 的到达情况，总结来说：与孩子有关系的节点一定与祖先有关系，但与祖先有关系的节点不一定与孩子有关系。因此可以写出 $s_i|s_j=s_i$ 。但是呢，很容易想到，如果   $a_{i,j}=0$ 的话，那么 $i$ 就不是 $j$ 的祖先，则一定不存在 $s_i|s_j=s_i$ 。还有另一种情况：   $s_i=s_j$ ，此时就是上图的情况， $i$ 和 $j$ 在一条没有分叉的链上，那么，怎样交换 $i$ 和 $j$ 的位置都不会改变情况，假设链上有 $nums$ 个，情况数有$nums!$ 中，其中 $nums!$ 表示 $nums$ 的阶乘。显然，对于 $∀i∈[1,n]$ ，要满足 $a_{i,1}=1,a_{1,i}=1$ ，汇总一下：

> $∀i\in[1,n]a_{i,1}=1,a_{1,i}=1$。
>
>当且仅当 $a_{i,j}=1 $时， $s_i|s_j=s_i$ 或者 $s_i|s_j=s_j$。
>
>当有 $nums$ 个 $s_i$ 相等时，情况数是 $nums$ 的阶乘（相当于 $nums!$）。

OK ，上代码：

```cpp
#include <bits/stdc++.h>
using namespace std;
#define LL long long
const int maxn=405,mod=998244353;
LL fac[maxn];
void solve(){
	int n,a;cin>>n;
	bitset<maxn> s[maxn];
	bool vis[maxn];
	memset(vis,0,sizeof(vis));
	for(int i=1;i<=n;i++)
		for(int j=1;j<=n;j++)
			cin>>a,s[i][j]=a;
	//判断不合法情况
	for(int i=1;i<=n;i++)
		if(!s[i][1] || !s[1][i]){
			cout<<0<<endl;//第一行或第一列有0
			return ;
		}
	for(int i=2;i<=n;i++)
		for(int j=2;j<=n;j++)
			if(((s[i]|s[j])==s[i])||((s[i]|s[j])==s[j])){
				if(!s[i][j]){//i是j的倍数或j是i的倍数但s[i][j]!=1
					cout<<0<<endl;
					return ;
				}
			}else{
				if(s[i][j]){//i不是j的倍数或j不是i的倍数但s[i][j]==1
					cout<<0<<endl;
					return ;
				}
			}
	LL ans=1;
	for(int i=2;i<=n;i++)
		if(!vis[i]){
			int cnt=1;
			for(int j=i+1;j<=n;j++) 
				if(s[i]==s[j]) ++cnt,vis[j]=1;
			ans=ans*fac[cnt]%mod;
		}
	cout<<ans<<endl;
}
int main(){
	int T;
	cin>>T;
	fac[0]=1;
	for(int i=1;i<maxn;i++)
		fac[i]=fac[i-1]*i%mod;
	while(T--) solve();
	return 0;
}
```

---

### 题解 5：题解：AT_arc197_d 祖孙关系

- 作者：CocoonBroken（UID 1040109）
- 发布时间：2025-07-25 16:47
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/vwresv20

~~背景：模考放这道题因为时间不够没打完。~~

题意已经够简洁了不再赘述。

思路：根据题意得知，若 $a_{i,j}$ 为 $1$，则 $i$ 是 $j$ 的祖先或 $j$ 是 $i$ 的祖先，即 $i$ 和 $j$ 在同一条链上。题目明确以 $1$ 为根，所以 $a_{1,i}$ 一定都为 $1$，否则无解。还有题目保证 $a_{i,j}$ 等于 $a_{j,i}$。

如果 $a_{i,j}$ 全为 $1$，则形成的树是一条链，答案就是 $n-1$ 的阶乘对 $998244353$ 取模的结果。

在下文中定义：
1. $i$ 包含 $j$ 表示 $a_{j,k}$ 为 $1$，则 $a_{i,k}$ 一定为 $1$；
2. $i$ 对于 $k$ 与 $j$ 并列表示 $k$ 包含 $i$ 和 $j$ 且 $i$ 不等于 $j$；
3. $i$ 与 $j$ 相等表示 $a_{i,k}$ 与 $a_{j,k}$ 相同。

易得，若 $i$ 与 $j$ 对于 $k$ 并列，则 $i$ 和 $j$ 都是 $k$ 的子孙节点。若 $i$ 包含 $j$，我们可以将 $i$ 和 $j$ 间连一条有向边，这样每个包含 $j$ 的 $i$ 都有一条连向 $j$ 的有向边。

我们可以先采用类似缩点的方式，把相等的 $i$ 和 $j$ 缩成一个点再连边，接着可以采用拓扑排序的方式判断是否连通并建出树。容易发现包含 $j$ 的 $i$ 都有一条连向 $j$ 的边，每次去掉一层则会得到 $i$ 包含的 $j$ 中最大的 $j$。

最后就是计算答案，设相等的 $i$ 的数量为 $x$，若 $i$ 为 $1$，则贡献的答案为 $i-1$ 的阶乘，否则为 $i$ 的阶乘。

计算答案前需要判断建出的树是否符合题目要求的树。

比较抽象，可以结合代码理解：
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
#define IOS ios::sync_with_stdio(false);cin.tie(0);cout.tie(0)
#define endl '\n'
const int N=405;
const int Mod=998244353;
int t,n;
int a[N][N];
string b[N];
int cnt;
int id[N],w[N];
vector<int>p[N];
vector<int>g[N],newg[N];
int in[N];
bool vis[N];
inline int get_opt(string x,string y){
	if(x==y)return 1;//相同
	bool fx=false,fy=false;
	for(int i=0;i<n;i++){
		if(x[i]=='1'&&y[i]=='0')fx=true;
		if(x[i]=='0'&&y[i]=='1')fy=true;
	} 
	if(fx&&fy)return 2;//并列
	if(fx)return 3;//x包含y
	if(fy)return 4;//y包含x 
}
int sum[N];
inline int dfs(int x){//计算答案
	int res=(x==1?sum[w[x]-1]:sum[w[x]]);
	int len=newg[x].size();
	for(int i=0;i<len;i++){
		int y=newg[x][i];
		res=(res*dfs(y))%Mod;
	}
	//cout<<x<<" "<<res<<endl;
	return res;
}
int aa[N][N];//新的树
vector<int>pt;
inline void check(int x){//判断树是否与原树相同
	int len=p[x].size();
	for(int i=0;i<len;i++)pt.push_back(p[x][i]);
	len=newg[x].size();
	for(int i=0;i<len;i++){
		int y=newg[x][i];
		check(y);
	}
	len=pt.size();
	for(int i=0;i<len;i++){
		for(int j=0;j<len;j++){
			aa[pt[i]][pt[j]]=1;
		}
	}
	len=p[x].size();
	for(int i=0;i<len;i++)pt.pop_back();
	return;
}
signed main(){
	IOS;
	cin>>t;
	sum[0]=1;
	for(int i=1;i<N;i++)sum[i]=(sum[i-1]*i)%Mod;
	while(t--){
		cin>>n;
		string s="";
		for(int i=1;i<=n;i++)s=s+"1";
		for(int i=1;i<=n;i++){
			for(int j=1;j<=n;j++){
				aa[i][j]=0;
			}
		}
		for(int i=1;i<=n;i++)p[i].clear(),g[i].clear(),id[i]=in[i]=w[i]=0,vis[i]=false,newg[i].clear();
		//以上是初始化
		for(int i=1;i<=n;i++){
			b[i]="";
			for(int j=1;j<=n;j++){
				cin>>a[i][j];
				b[i]=b[i]+char(a[i][j]+'0');
			}
		}
		if(b[1]!=s){
			cout<<0<<endl;
			continue;
		}
		cnt=0;
		for(int i=1;i<=n;i++){//缩点
			if(!id[i])++cnt,id[i]=cnt,p[id[i]].push_back(i),w[id[i]]++;
			for(int j=1;j<=n;j++){
				if(i==j)continue;
				if(b[i]==b[j]){
					if(!id[j]){
						id[j]=id[i];
						p[id[i]].push_back(j);
						w[id[i]]++;
					}
				}
			}
		}
		for(int i=1;i<=cnt;i++){//建图
			string bi=b[p[i][0]];
			for(int j=i+1;j<=cnt;j++){
				string bj=b[p[j][0]];
				int opt=get_opt(bi,bj);
				if(opt<=2)continue;
				if(opt==3)g[i].push_back(j),in[j]++;
				else g[j].push_back(i),in[i]++;
			}
		}
		queue<int>q;
		int num=0;
		for(int i=1;i<=cnt;i++)if(!in[i])q.push(i),num++;
		if(num>1){//只能有一个根
			cout<<0<<endl;
			continue;
		}
		else{
			while(!q.empty()){//拓扑
				int x=q.front();
				q.pop();
				vis[x]=true;
				int len=g[x].size();
				for(int i=0;i<len;i++){
					int y=g[x][i];
					in[y]--;
					if(!in[y]){
						q.push(y);
						newg[x].push_back(y);//建新图
					}
				}
			}
			bool fla=false;
			check(1);
			for(int i=1;i<=n;i++){//判断是否符合原图
				for(int j=1;j<=n;j++){
					if(a[i][j]!=aa[i][j]){
						fla=true;
						cout<<0<<endl;
						break;
					}
				}
				if(fla)break;
			}
			if(fla)continue;
			for(int i=1;i<=cnt;i++){//判断是否连通
				if(!vis[i]){
					fla=true;
					cout<<0<<endl;
					break;
				}
			}
			if(fla)continue;
			cout<<dfs(1)<<endl;//符合输出答案
		}
	}
	return 0;
} 
```
[记录](https://atcoder.jp/contests/arc197/submissions/67888344)。

---

### 题解 6：题解：AT_arc197_d [ARC197D] Ancestor Relation

- 作者：ax_by_c（UID 622711）
- 发布时间：2025-05-09 18:14
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/ouosoyjo

考虑有解怎么做，对于任意一颗树，将根和有多个儿子的节点与儿子之间的边断掉可以得到若干链，容易发现一条链上的节点可以任意排列。

不难发现两个点 $x,y$ 在一条链上等价于 $a_x=a_y$，容易找出所有链，算排列数即可。

于是问题变成判无解，因为树本质都是相同的所以可以随便构造一个出来。考虑按照 $\lvert a_i\rvert$ 排序并把 $1$ 放最后，然后对每个点找到后面第一个包含它的点作为父亲。此时 $a$ 相同的点就会构成一条链，链顶则会找到其可能的最深祖先，所以是对的。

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
const ll mod=998244353;
const int N=405;
int n,id[N],fa[N];
bitset<N>a[N],g[N];
ll fac[N];
bool cmp(int x,int y){
    if(a[x].count()==a[y].count())return x>y;
    return a[x].count()<a[y].count();
}
struct DSU{
    struct node{
        int fa,sz;
    }a[N];
    void Init(int n){
        rep(i,1,n)a[i]={i,1};
    }
    int find(int x){
        if(a[x].fa==x)return x;
        return a[x].fa=find(a[x].fa);
    }
    bool meg(int x,int y){
        x=find(x),y=find(y);
        if(x==y)return 0;
        if(a[x].sz<a[y].sz)swap(x,y);
        a[y].fa=x;
        a[x].sz+=a[y].sz;
        return 1;
    }
}dsu;
void slv(){
    scanf("%d",&n);
    rep(i,1,n)a[i]=0;
    rep(i,1,n)rep(j,1,n){
        int x;
        scanf("%d",&x);
        a[i][j]=x;
    }
    rep(i,1,n)id[i]=i;
    sort(id+1,id+1+n,cmp);
    if(id[n]!=1){
        puts("0");
        return ;
    }
    rep(i,1,n-1){
        fa[id[i]]=0;
        rep(j,i+1,n)if((a[id[i]]&a[id[j]])==a[id[i]]){
            fa[id[i]]=id[j];
            break;
        }
        if(!fa[id[i]]){
            puts("0");
            return ;
        }
    }
    rep(i,1,n)g[i]=0;
    rep(i,1,n){
        int p=i;
        while(p){
            g[i][p]=g[p][i]=1;
            p=fa[p];
        }
    }
    rep(i,1,n)if(g[i]!=a[i]){
        puts("0");
        return ;
    }
    dsu.Init(n);
    rep(x,2,n)rep(y,2,n)if(a[x]==a[y])dsu.meg(x,y);
    fac[0]=1;
    rep(i,1,n)fac[i]=fac[i-1]*i%mod;
    ll ans=1;
    rep(i,1,n)if(dsu.find(i)==i)ans=ans*fac[dsu.a[i].sz]%mod;
    printf("%lld\n",ans);
}
void main(){
	int T=1;
	// int csid=0;scanf("%d",&csid);
    scanf("%d",&T);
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

### 题解 7：题解：AT_arc197_d [ARC197D] Ancestor Relation

- 作者：wl2009（UID 512724）
- 发布时间：2025-05-08 10:16
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/s445ysjf

记 $s_i = \sum_{j = 1} ^ n A_{i,j}$，其中 $n$ 为当前子树大小。每次找到除根外未被打上标记且 $s_i$ 最大的 $i$，将其设为根的一个孩子。记 $c = \sum_{j = 1} ^ n [A_i = A_j]$，$c$ 的具体含义为 $i$ 所在的极大的链的链长。我们可以发现若 $i$ 能成为根的孩子，则任意的满足 $A_i = A_j$ 的 $j$ 都能将 $i$ 替掉，所以答案要乘上 $c$。将与 $i$ 有祖先后代关系的点 $j$ 打上标记，如果 $j$ 已经被打上标记或者 $A_j \subsetneq A_i$，则说明答案为 $0$，因为一个点不可能有两个不存在祖先后代关系的祖先。然后递归进以 $i$ 为根的子树即可。

还有一种更简洁的做法。我们枚举 $i$ 和 $j$，若 $A_i = A_j$，则将 $i$ 所在的点集 与 $j$ 所在的点集合并，若 $A_{i,j} = 1$ 且 $A_i$ 和 $A_j$ 之间不存在被包含关系，则答案为 $0$。最后答案即为每个点所在的集合大小的阶乘之积，原因同上文。将 $A_i$ 由数组替换成 bitset 可以把时间复杂度从 $O(n ^ 3)$ 降为 $O(\frac{n ^ 3}{\omega})$。

---

### 题解 8：题解：AT_arc197_d [ARC197D] Ancestor Relation

- 作者：chenzefan（UID 1046121）
- 发布时间：2025-11-28 21:46
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/5rfyuirb

[题目传送门](https://www.luogu.com.cn/problem/AT_arc197_d)
## 思路
好题要赞，建议评蓝。

### 题目描述
---
> 给你一个 $N\times N$ 的矩阵 $A$，其中每一项只会是 $0$ 或 $1$。
> 
> 请找出有多少种不同的 $N$ 个点的树 $G$，使得：
> 
> $\forall 1\le i,j\le N,A_{i,j}=1$，当且仅当 $i=j$，或以结点 $1$ 为根时，$i$ 是 $j$ 的祖先或 $j$ 是 $i$ 的祖先。
> 
> 两棵树不同，当且仅当存在两个结点 $i,j$，在其中一棵树上它们之间有直接连边而在另一棵树上没有。
> 
> 请输出答案对 $998244353$ 取模后的结果。

---
这题显而易见的位运算。

我们令 $N \times N$ 的矩阵为 $A_{i,j}$，则不妨用一个 bitset 表示每一行中 $a_j$ 的 $0$ 或 $1$ 总体情况。我们令这个 bitset 为 $s_i$。

根据题目定义，我们有若 $a_{i,j}=1（i \not = j）$，则 $i$ 和 $j$ 为祖先关系，即要么 $i$ 是 $j$ 的祖先，要么 $j$ 是 $i$ 的祖先。所以 $i$ 和 $j$ 同链。因为题目说 $1$ 为根，则 $\forall i \in [1,N]，a_{i,1}=a_{1,i}=1$。可以判掉一部分无解情况。

定义 $i$ 和 $j$ 有关系当且仅当 $a_{i,j}=a_{j,i}=1$。

我们有如下结论：

结论 $1$：与子树内节点有关系的节点一定与祖先有关系。\
结论 $2$：与祖先有关系的节点不一定与子树内节点有关系。

证明：

与子树内节点的节点一定在子树内的点到根节点 $1$ 的唯一路径上（唯一链），而祖先一定处于这个位置（祖先的定义），所以结论 $1$ 成立。

同理，我们可以举出“与祖先有关系的节点一定与子树内节点有关系。”的反例。例如，我们设祖先为 $k$，若 $k$ 节点分叉，随意选 $2$ 条链即可举出反例。

所以我们有公式，一下钦定 $i$ 处于 $j$ 上面：

- 若 $a_{i,j}=a_{j,i}=1$，则 $s_i$ 一定包含 $s_j$，即 $s_i \mid s_j =s_i$。
- 若 $a_{i,j}=a_{j,i}=0$，则一定不存在 $s_i \mid s_j =s_i$。

同时还有 $s_i=s_j$ 的情况。则可以再次判掉剩下的无解情况。

接下来考虑有解情况。根据上面的推导，我们发现交换 $i$ 和 $j$ 的位置不会改变情况，假设链上有 $cnt$ 个，很明显排列组合一下情况数有 $cnt!$。

所以预处理一下阶乘，在算一下即可。

bitset 维护做到了 $O(\frac{n^3}{w})$。可以尝试推导一下时间复杂度。

## 代码
```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
const int N=405;
const int mod=998244353;
int t,n,jc[N];
bool vis[N];
signed main(){
	jc[0]=1;
	for(int i=1;i<=400;i++) jc[i]=jc[i-1]*i%mod;
	scanf("%lld",&t);
	while(t--){
		scanf("%lld",&n);
		memset(vis,0,sizeof(vis));
		bitset <N> s[N];
		memset(vis,0,sizeof(vis));
		for(int i=1;i<=n;i++)
			for(int j=1,x;j<=n;j++)
				scanf("%lld",&x),s[i][j]=x;
		bool f=0;
		for(int i=1;i<=n;i++)
			if(!s[i][1]||!s[1][i]){f=1;break;}
		if(f==1){printf("0\n");continue;}
		for(int i=2;i<=n;i++){
			for(int j=2;j<=n;j++)
				if((((s[i]|s[j])==s[i])||((s[i]|s[j])==s[j]))&&!s[i][j]){f=1;break;}
				else if((s[i]|s[j])!=s[i]&&(s[i]|s[j])!=s[j]&&s[i][j]){f=1;break;}
		    if(f==1) break;
		}
		if(f==1){printf("0\n");continue;}
		int ans=1;
		for(int i=2;i<=n;i++)
			if(!vis[i]){
				int cnt=1;
				for(int j=i+1;j<=n;j++) 
					if(s[i]==s[j]) cnt++,vis[j]=1;
				ans=ans*jc[cnt]%mod;
			}
		printf("%lld\n",ans);
	}
	return 0;
}

```
撒花！

---

### 题解 9：题解：AT_arc197_d [ARC197D]Ancestor Relation

- 作者：yaoyuchen2021（UID 612070）
- 发布时间：2025-09-29 14:25
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/0mqr64qf

# 题目大意
给定一个 $n\times n$ 的矩阵，$a_{i,j}=1$ 当且仅当 $i,j$ 两点在树上有祖先关系，求这样的树的个数。

# 解题思路
下文 $a_i$ 表示 $a$ 数组中第 $i$ 行写成一个二进制数得到的值，$x|y$ 表示**或运算**而非整除。

观察发现，生成的树有如下性质：
1. 如果 $i$ 在树上是 $j$ 的祖先，那么显然 $j$ 的儿子都有 $i$ 这个祖先，$j$ 的祖先都与 $i$ 有祖先关系，但是 $i$ 的儿子不一定都与 $j$ 有祖先关系，也即 $a_i|a_j=a_i$。反之，若 $a_i|a_j=a_i(a_i\neq a_j)$，$i$ 就是 $j$ 的祖先。
2. 如果存在一系列 $a_{x_1}=a_{x_2}=\dots =a_{x_k}$，它们在树上形成一条长度为 $k$ 的链，链中的点可以任意交换。
3. 若 $a_i$ 与 $a_j$ 不相等，要不无法交换，要不交换前后树的形态不发生改变（及两个同父亲的叶子节点互换）。

根据第一条，我们可以判断给定的矩阵能否构成合法的树：对于每个 $a_{i,j}=1$，判断 $a_i|a_j=a_i$ 或者 $a_i|a_j=a_j$ 是否成立，如果都成立，那么这棵树就可以被建出来，否则就不行。（这里其他题解还反过来判了一个 $a_i|a_j=a_i$ 成立时 $a_{i,j}$ 是否都为 $1$，这其实是不用判的，题目中规定了 $a_{j,j}=1$，所以如果 $a_i|a_j=a_i$，$a_{i,j}$ 一定等于 $1$。）

接着，根据第二、三条，可以求出树的数量：有且仅有相同的 $a_i$ 可以互换，所以这个答案就是每种 $a_i$ 数量的阶乘的乘积。

把矩阵的一行转化为一个二进制数可以使用 bitset。

# AC Code
```cpp
#include <bits/stdc++.h>
#define int long long//勿忘
#define For(i,x,y) for(int i=x;i<=y;i++)
using namespace std;
const int p=998244353;
int T,f[405],n,x,t[405],ans;
bitset<405> a[405];
void solve()
{
    cin>>n;ans=1;
    for(int i=1;i<=n;i++){t[i]=0;a[i].reset();}//多测清空
    For(i,1,n)For(j,1,n){cin>>x;a[i][j]=x;}
    For(i,1,n)if(!a[i][1]){cout<<"0\n";return ;}//如果与 1 没有祖先关系，就是图不连通，直接返回0
    For(i,2,n)For(j,2,n)if(a[i][j])
        if((a[i]|a[j])!=a[i]&&(a[i]|a[j])!=a[j]){cout<<"0\n";return ;}//判断祖先关系是否满足条件
    For(i,2,n)For(j,2,i)if(a[i]==a[j]){t[j]++;break;}//全加到第一个与之相等的数上去
    For(i,1,n)ans=ans*f[t[i]]%p;
    cout<<ans<<"\n";
}
signed main()
{
    ios::sync_with_stdio(0), cin.tie(0), cout.tie(0);
    f[0]=1;For(i,1,400)f[i]=f[i-1]*i%p;//预处理阶乘
    cin>>T;while(T--)solve();
    return 0;
}
```

---

### 题解 10：题解：AT_arc197_d [ARC197D] Ancestor Relation

- 作者：wuxigk（UID 287029）
- 发布时间：2025-05-09 15:31
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/k8l9yzvm

通过精细化的实现，其实可以做到 $O(n^2)$ 的复杂度。

首先对于有解的情况，不难发现以下两个性质：

1. 将树根据“分叉点”拆成若干条链，则矩阵中两行相同当且仅当结点在同一条链上；

2. 一条链是另一条链的祖先当且仅当矩阵中对应元素为 $1$ 且前者所在行的 $1$ 的个数大于后者。

根据这两个性质，可以通过矩阵重建出树的结构，步骤如下：

首先使用字典树或基数排序将矩阵各行按照字典序进行排序，用时 $O(n^2)$。

然后按照字典序枚举每个结点，如果当前结点对应的矩阵中的行与上一个结点完全相同，则属于同一条链，否则新开一条链。通过这一步得到了所有链的划分，每条链用时 $O(n)$，总用时 $O(n^2)$。

最后，对每条链，找出其父链，父链根据以下两个特征唯一确定，每条链用时 $O(n)$，总用时 $O(n^2)$：

1. 矩阵中对应元素为 $1$；

2. 所在行的 $1$ 的个数比当前链大且尽可能小。

为了判断无解的情况，只需按照上面的步骤在链之间连边，如果连成的不是一颗合法的树（例如有环或不连通或结点 $1$ 所在的链不是根）则无解，如果是合法的树就重算一遍矩阵，如果与输入矩阵不一致也无解，显然这样的判断是充分的，且可以在 $O(n^2)$ 时间内完成。

考虑如何统计答案，对于结点 $1$ 所在的链，除了结点 $1$ 之外，其余结点的顺序可以任意排列，对于其他链，所有结点的顺序都可以任意排列，因此答案呈现为若干个阶乘的乘积，通过预处理阶乘可以用 $O(n)$ 时间完成。

核心代码如下：
```cpp
int main() {
	int t = read();
	while (t--) {
		int n = read();
		vector a(n, vector<bool>(n));
		for (int i = 0; i < n; i++)
			for (int j = 0; j < n; j++)
				a[i][j] = read() == 1;
		vector<int> sorted(n);
		iota(sorted.begin(), sorted.end(), 0);
		for (int v = n - 1; v >= 0; v--) {
			vector<int> zero, one;
			for (auto u : sorted)
				(a[u][v] ? one : zero).push_back(u);
			int cnt0 = zero.size(), cnt1 = n - cnt0;
			for (int i = 0; i < cnt1; i++)
				sorted[i] = one[i];
			for (int i = 0; i < cnt0; i++)
				sorted[i + cnt1] = zero[i];
		}
		vector<vector<int>> chain;
		vector<int> in_chain(n, -1);
		for (int r = 0; r < n; r++) {
			int i = sorted[r];
			if (r == 0 || a[i] != a[sorted[r - 1]])
				chain.emplace_back();
			in_chain[i] = chain.size() - 1;
			chain.back().push_back(i);
		}
		if (in_chain[0] != 0) {
			cout << "0\n";
			continue;
		}
		int m = chain.size();
		vector<int> deg(n);
		for (int i = 0; i < n; i++)
			deg[i] = count(a[i].begin(), a[i].end(), true);
		vector b(m, vector<bool>(m));
		for (int i = 0; i < n; i++) {
			int p = -1, mindeg = n + 1;
			for (int j = 0; j < n; j++) {
				if (!a[i][j])
					continue;
				if (deg[j] > deg[i] && deg[j] < mindeg) {
					p = in_chain[j];
					mindeg = deg[j];
				}
			}
			if (p != -1)
				b[in_chain[i]][p] = b[p][in_chain[i]] = true;
		}
		int ecnt = 0;
		for (auto& bb : b)
			ecnt += count(bb.begin(), bb.end(), true);
		ecnt /= 2;
		if (ecnt != m - 1) {
			cout << "0\n";
			continue;
		}
		vector vis(m, false);
		function<void(int)> dfs1 = [&](int u) {
			vis[u] = true;
			for (int v = 0; v < m; v++)
				if (b[u][v] && !vis[v])
					dfs1(v);
			};
		dfs1(0);
		if (count(vis.begin(), vis.end(), true) != m) {
			cout << "0\n";
			continue;
		}
		vector child(m, vector<int>());
		function<void(int, int)> dfs2 = [&](int u, int p) {
			child[u].push_back(u);
			for (int v = 0; v < m; v++)
				if (b[u][v] && v != p) {
					dfs2(v, u);
					for (auto ch : child[v])
						child[u].push_back(ch);
				}
			};
		dfs2(0, -1);
		vector c(n, vector<bool>(n));
		for (int i = 0; i < m; i++) {
			for (auto u : chain[i])
				for (auto j : child[i])
					for (auto v : chain[j])
						c[u][v] = c[v][u] = true;
		}
		bool fail = false;
		for (int i = 0; i < n; i++)
			if (a[i] != c[i]) {
				fail = true;
				break;
			}
		if (fail) {
			cout << "0\n";
			continue;
		}
		m998 res = fac[chain[0].size() - 1];
		for (int i = 1; i < m; i++)
			res = res * fac[chain[i].size()];
		cout << res << '\n';
	}
	return 0;
}
```

---

### 题解 11：题解：AT_arc197_d [ARC197D] Ancestor Relation

- 作者：EzSun（UID 1020531）
- 发布时间：2026-09-24 20:18
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/13eka01f

好题啊。

设 $path_{i,j}$ 表示题目给出的邻接矩阵。

首先考虑一下怎么判断无解。有关根节点的无解是易处理的。同时若存在 $i,j$ 使得 $path_i \in path_j$ 且 $path_{i,j}=0$ 或 $path_i \notin path_j$ 且 $path_{i,j}=1$ 都无解。因为对于一个祖先后代关系的点对，后代的 $path$ 一定是被祖先的 $path$ 所包含的。

发现对于一条链来说，其上所有点的 $path$ 都相等。而有且仅有链上的点是可以重排产生贡献的，因此直接统计相同的 $path$ 的点数再阶乘统计贡献即可。具体实现可以用 bitset。复杂度 $O(\frac{n^3}{w})$。

## Code
```cpp
#include<bits/stdc++.h>
using namespace std;
#define gc getchar
#define ll long long
const int N = 407, P = 998244353;
int Task;
int n; 
bitset<N>mp[N];
bool vis[N];
ll fac[N];
int read(){
	int res = 0;
	char c = gc();
	while(c < '0' || c > '9') c = gc();
	while(c >= '0' && c <= '9'){
		res = (res << 1) + (res << 3) + (c - 48);
		c = gc();
	}
	return res;
}
void Init(){
	for(int i = 1; i <= n; i++){
		for(int j = 1; j <= n; j++) mp[i][j] = 0;
		vis[i] = 0;
	}
}
void Main(){
	Init();
	n = read();
	for(int i = 1; i <= n; i++){
		for(int j = 1; j <= n; j++){
			mp[i][j] = read();
		}
	}
	for(int i = 1; i <= n; i++){
		if(!mp[1][i]){
			printf("0\n");
			return;
		}
	}
	for(int i = 1; i <= n; i++){
		for(int j = 1; j <= n; j++){
			if((mp[i] | mp[j]) == mp[i] || (mp[i] | mp[j]) == mp[j]){
				if(!mp[i][j]){
					printf("0\n");
					return;
				}
			}
			else{
				if(mp[i][j]){
					printf("0\n");
					return;
				}
			}
		}
	} 
	ll ans = 1;
	for(int i = 2; i <= n; i++){
		if(vis[i]) continue;
		else vis[i] = 1;
		int cnt = 1;
		for(int j = i + 1; j <= n; j++){
			if(mp[i] == mp[j]){
				cnt++;
				vis[j] = 1;
			}
		}
		ans = ans * fac[cnt] % P;
	}
	printf("%lld\n", ans);
}
void LYY(){
	fac[0] = 1;
	for(int i = 1; i <= N - 7; i++) fac[i] = fac[i - 1] * i % P;
}
int main(){
	LYY();
	Task = read();
	while(Task--) Main();
	return 0;
} 
```

---

### 题解 12：AT_arc197_d 题解

- 作者：huangrenheluogu（UID 461359）
- 发布时间：2025-05-08 08:40
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/4l6jznm8

每次询问是不是祖先、后代关系。如果确定了当前子树的根 $rt$，可以根据这个划分出下一层的子树的一个根节点 $u$，其子树内的点 $v$ 必然满足 $a_{u,v}=1$；不是其子树内的点 $w$ 必然满足 $a_{u,w}=0$。因此，维护连通块即可。

如果是链状情况可能算重，表现为这个子树存在若干 $u$，满足对于这个子树内其他点 $v$，都有 $a_{u,v}=1$，这些点是等价的，判断一下随便找一个点做根即可。

复杂度 $\mathcal{O}(n^3)$。

```cpp
#include<bits/stdc++.h>
using namespace std;
const int N = 405, mod = 998244353;
int T, n, a[N][N], fa[N], ans, cnt[N];
vector<int> vc;
inline int getfa(int x){
    return fa[x] == x ? x : fa[x] = getfa(fa[x]);
}
inline void Merge(int x, int y){
    x = getfa(x), y = getfa(y);
    if(x == y) return ;
    fa[x] = y;
}
inline int work(vector<int> vc, int rt){
    if(rt == -1) return 0;
    if(vc.size() == 1) return 1;
    for(auto it = vc.begin(); it != vc.end(); it++){
        if((*it) == rt) {
            vc.erase(it);
            break ;
        }
    }
    for(int x : vc){
        a[x][rt] = a[rt][x] = 0, cnt[x]--;
    }
    for(int x : vc) fa[x] = x;
    for(int x : vc) for(int y : vc) if(a[x][y]){
        Merge(x, y);
    }
    for(int x : vc){
        fa[x] = getfa(x);
    }
    vector<int> nw;
    sort(vc.begin(), vc.end(), [&](int x, int y){
        return fa[x] < fa[y];
    });
    int sz = vc.size(), res = 1, coef, nrt;
    for(int i = 0, j; i < sz; i = j + 1){
        j = i;
        while(j + 1 < sz && fa[vc[j + 1]] == fa[vc[i]]) j++;
        nw.clear();
        for(int k = i; k <= j; k++) nw.push_back(vc[k]);
        coef = 0, nrt = -1;
        for(int o : nw) if(cnt[o] == nw.size()) coef++, nrt = o;
        res = 1ll * res * coef % mod * work(nw, nrt) % mod;
    }
    return res;
}
inline void solve(){
    scanf("%d", &n);
    for(int i = 1; i <= n; i++) for(int j = 1; j <= n; j++){
        scanf("%d", &a[i][j]);
    }
    for(int i = 1; i <= n; i++){
        cnt[i] = 0;
        for(int j = 1; j <= n; j++) cnt[i] += a[i][j];
    }
    if(cnt[1] ^ n){
        puts("0");return ;
    }
    ans = 1;
    vc.clear();
    for(int i = 1; i <= n; i++) vc.push_back(i);
    ans = work(vc, 1);
    printf("%d\n", ans);
}
int main(){
    // freopen("data.in", "r", stdin);
    // freopen("code.out", "w", stdout);
    scanf("%d", &T);
    while(T--){
        solve();
    }
    return 0;
}
```

---

