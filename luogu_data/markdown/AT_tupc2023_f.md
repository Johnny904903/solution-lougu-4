# AT_tupc2023_f Hotel

- 难度：提高+/省选−（difficulty=4）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_tupc2023_f

## 题目描述

有一个长度为 $1$ 的整数序列 $A=(1)$。现给出 $Q$ 个查询，请按顺序依次处理这些查询。

查询共有以下 $3$ 种类型。

每次查询处理前，设当前的数列 $A$ 长度为 $n$，为 $A=(a_{1},a_{2},\dots,a_{n})$。

- `1 x` ：将 $A$ 替换为长度为 $n+1$ 的数列 $(x,a_{1},a_{2},\dots,a_{n})$。
- `2 x` ：将 $A$ 替换为长度为 $2n$ 的数列 $(x,a_{1},x,a_{2},\dots,x,a_{n})$。
- `3 x` ：如果 $x>n$，输出 $-1$；否则输出 $a_{x}$。

## 输入格式

输入从标准输入读入，格式如下所示：

> $Q$ $t_1$ $x_1$ $t_2$ $x_2$ ⋮ $t_Q$ $x_Q$

这里，$t_i$ $(1\leq i\leq Q)$ 表示第 $i$ 个查询的类型，是 $1$、$2$ 或 $3$ 中的一个整数。

## 输出格式

设查询中满足 $t_i=3$ 的有 $q$ 次。请输出 $q$ 行，第 $j$ 行输出第 $j$ 次此类查询的答案。

## 样例

### 样例输入 #1

```text
6
1 4
3 3
1 3
3 2
2 3
3 2
```

### 样例输出 #1

```text
-1
4
3
```

### 样例输入 #2

```text
8
1 8
2 5
2 5
3 7
3 8
3 9
2 3
3 1
```

### 样例输出 #2

```text
5
1
-1
3
```

## 提示

### 样例解释 1

查询 $1$ 前：$A=(1)$  
查询 $1$ 后：$A=(4,1)$  
查询 $2$ 后：$A=(4,1)$  
查询 $3$ 后：$A=(3,4,1)$  
查询 $4$ 后：$A=(3,4,1)$  
查询 $5$ 后：$A=(3,3,3,4,3,1)$  
查询 $6$ 后：$A=(3,3,3,4,3,1)$  
如上所示。

### 数据范围

- $1 \leq Q \leq 2\times 10^5$
- $1\leq x\leq 10^{9}$
- 至少存在一个输出查询
- 输入均为整数

由 ChatGPT 5 翻译

## 题解（共 2 篇，已抓取 2 篇）

### 题解 1：题解：AT_tupc2023_f Hotel

- 作者：折雾赴海（UID 1690315）
- 发布时间：2026-08-09 12:28
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/qx79otuv

考试题，没打这场，赛后胡了一个代码很狗屎的正推做法，看题解发现可以逆推。

首先是一个显然的观察，我只需要维护前 $10^9$ 位就够了。接着正难则反，考虑逆推，一种暴力的方法是倒着枚举之前的操作序列，对于操作一将 $x$ 减一，操作二判断一下 $x$ 的奇偶性，奇输出答案，偶就把 $x$ 除以 $2$。考虑优化这个过程，注意到最多经过 $\log$ 次除以二操作，主要瓶颈在于逆推操作一，于是我们把连续的操作一给绑成一块，逆推时判断长度是否 $>x$ 即可。

参考了一点考试 std 的实现（这个实现实在是太优美了！）。

```cpp
#include<bits/stdc++.h>
#define int long long 
using namespace std;
const int N=2e6+5,INF=1e9;
vector<int>v[N];// 按照操作二将操作分层
int a[N],n,tot;
signed main(){
    int q;cin>>q;
    n=1;
    v[0].push_back(1);
    while (q--){
        int op,x;cin>>op>>x;
        if (op==1){v[tot].push_back(x);n=min(n+1,INF);}
        else if (op==2){a[++tot]=x;n=min(n*2,INF);}
        else {
            if (x>n){cout<<"-1\n";continue;}
            int k=tot;
            while (1){
                if (x>v[k].size())x-=v[k].size();
                else {cout<<v[k][v[k].size()-x]<<'\n';break;}
                if (x%2==1){cout<<a[k]<<'\n';break;}
                x/=2;k--;
            }
        }
    }
}
```

---

### 题解 2：【构造】AT_tupc2023_f Hotel

- 作者：LeftChild（UID 737242）
- 发布时间：2026-07-26 21:34
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/i2csjaw6

先考虑只有操作 $2$ 的情形，每次操作 $2$ 均会将序列长度增加一倍。且此时奇数位即为新加入的数。而原来第 $i$ 个数将变成第 $2i$ 个数。因此对于要找的位置 $x$，可以倒序处理（相当于回溯到上一个版本的序列），每次除以 $2$，直到 $x$ 为奇数。这时说明它是本次加入的数。单次操作时间复杂度为 $O(\log x)$。

每次遇到操作 $1$，则相当于上一个版本每个数编号增加 $1$。因此，若 $x=1$，则要找的数恰好为当前加入的值，否则令 $x\leftarrow x-1$ 即可回溯到上一版本查找。

但是如果操作 $1$ 数量较多，单次询问时间复杂度会退化到 $O(Q)$ 级别。因此考虑将每两个操作 $2$ 之间的操作 $1$ 合并。设这一段时间内操作 $1$ 数量为 $k$，则当 $x\le k$ 时，答案在这一些操作所加入的数中。否则，令 $x\leftarrow x-k$ 即可。这样，可以在 $O(1)$ 时间内处理每个操作 $2$ 及其之前一段的操作 $1$。单次询问时间复杂度还是 $O(\log x)$。

:::success[[AC](https://atcoder.jp/contests/tupc2023/submissions/77882435) 代码]
```cpp line-numbers
#include<bits/stdc++.h>
using namespace std;
const int maxn=2e6+10;
const int inf=1e9;
int q,T,k,n,b[maxn];
vector<int>a[maxn];
int main(){
    // freopen("seq.in","r",stdin);
    // freopen("seq.out","w",stdout);
    ios::sync_with_stdio(false);
    cin.tie(0);
    cin>>q;
    n=1;k=1;a[1].push_back(1);
    for(int i=1;i<=q;i++){
        int op,x;cin>>op>>x;
        if(op==1){
            a[k].push_back(x);
            n++;
        }
        else if(op==2){
            b[++k]=x;
            n=min(n*2,inf);
        }
        else{
            if(x>n){
                cout<<"-1\n";
                continue;
            }
            int j=k;
            while(1){
                if(x<=a[j].size()){
                    cout<<a[j][a[j].size()-x]<<"\n";
                    break;
                }
                x-=a[j].size();
                if(x%2==1){
                    cout<<b[j]<<"\n";
                    break;
                }
                x/=2;
                j--;
            }
        }
    }
    return 0;
}
:::

---

